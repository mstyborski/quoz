import Foundation
import PencilKit
import UIKit

// Format pliku jest ten sam co w odtwarzaczu WWW („qm-mowione/1”, opis w matura/mowione/mowione.js).
// Strona ma szerokość 1000 jednostek; czas w milisekundach od początku nagrania kroku.

struct Slad: Codable, Equatable {
    var k: Int              // kolor z palety
    var w: Double?          // grubość bazowa (jednostki strony); brak = 3,4
    var p: [Int]            // x, y, t, x, y, t, …
    var q: [Int]?           // nacisk 1–9 dla każdego punktu
}

struct Nagranie: Codable, Equatable {
    var czas: Int = 0
    var audio: String?      // data URL (audio/mp4, AAC)
    var slady: [Slad] = []
    var maTresc: Bool { audio != nil || !slady.isEmpty }
}

struct Krok: Codable, Equatable, Identifiable {
    var id = UUID()
    var pytanie: String
    var zapis: [String]
    var napis: String
    var nagranie = Nagranie()
    var odgTytul: String?
    var odgNapis: String?
    var odg: Nagranie?
}

struct Projekt: Codable, Equatable {
    var id: String
    var zrodlo: String
    var tresc: String
    var wysokosc: Int
    var kroki: [Krok]
}

enum Paleta {
    static let kolory: [UIColor] = [
        UIColor(red: 0x1b / 255, green: 0x2a / 255, blue: 0x4a / 255, alpha: 1),   // atrament
        UIColor(red: 0xd5 / 255, green: 0x5e / 255, blue: 0x00 / 255, alpha: 1),   // czerwony (błędy)
        UIColor(red: 0x00 / 255, green: 0x72 / 255, blue: 0xb2 / 255, alpha: 1),   // niebieski
    ]
    static let nazwy = ["Atrament", "Czerwony", "Niebieski"]
    /// grubości pióra w jednostkach strony (szerokość kreski PencilKit przy średnim nacisku)
    static let grubosci: [CGFloat] = [4.5, 6.5, 9.5]
    static let nazwyGrubosci = ["cienka", "średnia", "gruba"]

    static func najblizszy(_ c: UIColor) -> Int {
        var r: CGFloat = 0, g: CGFloat = 0, b: CGFloat = 0, a: CGFloat = 0
        c.getRed(&r, green: &g, blue: &b, alpha: &a)
        var best = 0, bd = CGFloat.greatestFiniteMagnitude
        for (i, k) in kolory.enumerated() {
            var r2: CGFloat = 0, g2: CGFloat = 0, b2: CGFloat = 0, a2: CGFloat = 0
            k.getRed(&r2, green: &g2, blue: &b2, alpha: &a2)
            let d = (r - r2) * (r - r2) + (g - g2) * (g - g2) + (b - b2) * (b - b2)
            if d < bd { bd = d; best = i }
        }
        return best
    }
}

/// Przeliczenia między kreskami PencilKit a śladami w formacie odtwarzacza.
enum Konwersja {
    /// kreski z płótna (współrzędne płótna, skala = szerokość płótna / 1000) → ślady strony
    static func slady(z kreski: [PKStroke], skala: CGFloat, start: Date) -> [Slad] {
        var wynik: [Slad] = []
        for kr in kreski {
            let sciezka = kr.path
            guard !sciezka.isEmpty else { continue }
            var p: [Int] = []
            var q: [Int] = []
            var szer: CGFloat = 0
            var ost: CGPoint? = nil
            let t0 = sciezka.creationDate.timeIntervalSince(start)
            for pt in sciezka {
                let loc = pt.location.applying(kr.transform)
                let x = loc.x / skala, y = loc.y / skala
                if let o = ost, abs(o.x - x) + abs(o.y - y) < 0.6 { continue }
                ost = CGPoint(x: x, y: y)
                let t = max(0, (t0 + pt.timeOffset) * 1000)
                p.append(Int(x.rounded())); p.append(Int(y.rounded())); p.append(Int(t.rounded()))
                // Apple Pencil: siła ok. 0–4; zwykłe pisanie 0,3–2
                q.append(min(9, max(1, Int((pt.force / 2.2 * 9).rounded()))))
                szer += pt.size.width / skala
            }
            let n = p.count / 3
            guard n > 0 else { continue }
            // w odtwarzaczu kreska ma szerokość w·1,75·(0,45 + q/9·0,9); przy średnim nacisku ≈ w·1,75
            let w = Double(szer / CGFloat(n)) / 1.75
            wynik.append(Slad(k: Paleta.najblizszy(kr.ink.color), w: (w * 10).rounded() / 10, p: p, q: q))
        }
        return wynik
    }

    /// ślady strony → kreski PencilKit w jednostkach strony (do pokazania należy przeskalować);
    /// doCzasu ogranicza kreski do chwili t (ms) przy podglądzie
    static func kreski(z slady: [Slad], doCzasu t: Int = .max) -> [PKStroke] {
        var wynik: [PKStroke] = []
        let baza = Date(timeIntervalSinceReferenceDate: 0)
        for s in slady {
            let n = s.p.count / 3
            guard n > 0, s.p[2] <= t else { continue }
            let w0 = CGFloat(s.w ?? 3.4) * 1.75
            var pkt: [PKStrokePoint] = []
            for i in 0..<n where s.p[3 * i + 2] <= t {
                let qi = s.q.map { CGFloat($0[min(i, $0.count - 1)]) } ?? 4.5
                let szer = w0 * (0.45 + qi / 9 * 0.9)
                pkt.append(PKStrokePoint(
                    location: CGPoint(x: s.p[3 * i], y: s.p[3 * i + 1]),
                    timeOffset: Double(s.p[3 * i + 2] - s.p[2]) / 1000,
                    size: CGSize(width: szer, height: szer),
                    opacity: 1,
                    force: qi / 9 * 2.2,
                    azimuth: 0,
                    altitude: .pi / 2))
            }
            if pkt.count == 1 { pkt.append(pkt[0]) }
            let sciezka = PKStrokePath(controlPoints: pkt, creationDate: baza.addingTimeInterval(Double(s.p[2]) / 1000))
            let kolor = Paleta.kolory[min(max(0, s.k), Paleta.kolory.count - 1)]
            wynik.append(PKStroke(ink: PKInk(.pen, color: kolor), path: sciezka, transform: .identity, mask: nil))
        }
        return wynik
    }
}

/// Wczytanie wzorca zadania i zapis pliku dla odtwarzacza.
enum Plik {
    static let adresDanych = "https://mstyborski.github.io/quoz/matura/mowione/dane/"

    static func katalog() -> URL {
        FileManager.default.urls(for: .documentDirectory, in: .userDomainMask)[0]
    }
    static func plikProjektu(_ id: String) -> URL { katalog().appendingPathComponent("\(id).projekt.json") }

    /// wzorzec z serwera: pytania, zapis i plan wypowiedzi, bez nagrania zastępczego
    static func wczytajWzorzec(_ id: String) async throws -> Projekt {
        guard let url = URL(string: adresDanych + id + ".json") else { throw URLError(.badURL) }
        let (dane, odp) = try await URLSession.shared.data(from: url)
        if let h = odp as? HTTPURLResponse, h.statusCode != 200 { throw URLError(.fileDoesNotExist) }
        return try zDanychOdtwarzacza(dane, id: id, zNagraniami: false)
    }

    /// odczyt pliku w formacie odtwarzacza (np. wcześniej pobranego z przeglądarki)
    static func zDanychOdtwarzacza(_ dane: Data, id: String, zNagraniami: Bool) throws -> Projekt {
        guard let j = try JSONSerialization.jsonObject(with: dane) as? [String: Any],
              let kroki = j["kroki"] as? [[String: Any]] else { throw CocoaError(.fileReadCorruptFile) }
        let zad = j["zadanie"] as? [String: Any] ?? [:]
        let strona = j["strona"] as? [String: Any] ?? [:]
        let nagr: (Any?) -> Nagranie = { x in
            guard zNagraniami, let d = x as? [String: Any],
                  let js = try? JSONSerialization.data(withJSONObject: d),
                  let n = try? JSONDecoder().decode(Nagranie.self, from: js) else { return Nagranie() }
            return n
        }
        return Projekt(
            id: (j["id"] as? String) ?? id,
            zrodlo: zad["zrodlo"] as? String ?? id,
            tresc: zad["tresc"] as? String ?? "",
            wysokosc: strona["h"] as? Int ?? 1100,
            kroki: kroki.map { k in
                let o = k["odgalezienie"] as? [String: Any]
                return Krok(
                    pytanie: k["pytanie"] as? String ?? "",
                    zapis: k["zapis"] as? [String] ?? [],
                    napis: k["napis"] as? String ?? "",
                    nagranie: nagr(k["nagranie"]),
                    odgTytul: o?["tytul"] as? String,
                    odgNapis: o?["napis"] as? String,
                    odg: o == nil ? nil : nagr(o?["nagranie"]))
            })
    }

    static func zapiszProjekt(_ p: Projekt, opis: String?) {
        guard let dane = try? JSONEncoder().encode(p) else { return }
        try? dane.write(to: plikProjektu(p.id), options: .atomic)
        guard let opis else { return }
        // kopie zapasowe: 15 ostatnich, w katalogu „kopie”
        let kat = katalog().appendingPathComponent("kopie", isDirectory: true)
        try? FileManager.default.createDirectory(at: kat, withIntermediateDirectories: true)
        let f = DateFormatter(); f.dateFormat = "yyyy-MM-dd_HH-mm-ss"
        let nazwa = "\(p.id)_\(f.string(from: Date()))_\(opis.replacingOccurrences(of: " ", with: "-")).projekt.json"
        try? dane.write(to: kat.appendingPathComponent(nazwa), options: .atomic)
        if let pliki = try? FileManager.default.contentsOfDirectory(atPath: kat.path) {
            let moje = pliki.filter { $0.hasPrefix(p.id + "_") }.sorted()
            for stary in moje.dropLast(15) { try? FileManager.default.removeItem(at: kat.appendingPathComponent(stary)) }
        }
    }

    static func wczytajProjekt(_ id: String) -> Projekt? {
        guard let d = try? Data(contentsOf: plikProjektu(id)) else { return nil }
        return try? JSONDecoder().decode(Projekt.self, from: d)
    }

    static func kopie(_ id: String) -> [URL] {
        let kat = katalog().appendingPathComponent("kopie", isDirectory: true)
        let pliki = (try? FileManager.default.contentsOfDirectory(atPath: kat.path)) ?? []
        return pliki.filter { $0.hasPrefix(id + "_") }.sorted().reversed().map { kat.appendingPathComponent($0) }
    }

    /// plik dla odtwarzacza WWW: mowione-<ID>.json
    static func eksport(_ p: Projekt) throws -> URL {
        func nagr(_ n: Nagranie) -> [String: Any] {
            var d: [String: Any] = ["czas": n.czas, "audio": n.audio.map { $0 as Any } ?? NSNull()]
            d["slady"] = n.slady.map { s -> [String: Any] in
                var x: [String: Any] = ["k": s.k, "p": s.p]
                if let w = s.w { x["w"] = w }
                if let q = s.q { x["q"] = q }
                return x
            }
            return d
        }
        let dane: [String: Any] = [
            "format": "qm-mowione/1",
            "id": p.id,
            "zastepcze": false,
            "autor": "MSt",
            "zrodloNagrania": "ipad-pencilkit",
            "wygladzanie": 0,
            "strona": ["w": 1000, "h": p.wysokosc] as [String: Any],
            "zadanie": ["zrodlo": p.zrodlo, "tresc": p.tresc] as [String: Any],
            "kroki": p.kroki.map { k -> [String: Any] in
                var d: [String: Any] = ["pytanie": k.pytanie, "zapis": k.zapis, "napis": k.napis, "nagranie": nagr(k.nagranie)]
                if let t = k.odgTytul {
                    d["odgalezienie"] = ["tytul": t, "napis": k.odgNapis ?? "", "nagranie": nagr(k.odg ?? Nagranie())] as [String: Any]
                } else { d["odgalezienie"] = NSNull() }
                return d
            },
        ]
        let json = try JSONSerialization.data(withJSONObject: dane)
        let url = FileManager.default.temporaryDirectory.appendingPathComponent("mowione-\(p.id).json")
        try json.write(to: url, options: .atomic)
        return url
    }
}
