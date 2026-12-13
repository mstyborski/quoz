import AVFoundation
import PencilKit
import SwiftUI

/// Stan aplikacji: projekt, płótno PencilKit, nagrywanie głosu i podgląd.
@MainActor
final class Studio: ObservableObject {
    @Published var projekt: Projekt?
    @Published var k = 0
    @Published var odgalezienie = false
    @Published var nagrywa = false
    @Published var odtwarza = false
    @Published var czas: TimeInterval = 0
    @Published var komunikat = ""
    @Published var kolor = 0 { didSet { ustawNarzedzie() } }
    @Published var grubosc = 1 { didSet { ustawNarzedzie() } }
    @Published var palcem = false { didSet { canvas.drawingPolicy = palcem ? .anyInput : .pencilOnly } }
    @Published var idZadania = "PP-2025-05-15"

    let canvas = PKCanvasView()
    private(set) var szerokosc: CGFloat = 0      // szerokość płótna w punktach
    private var skala: CGFloat { max(szerokosc, 1) / 1000 }
    private var rejestrator: AVAudioRecorder?
    private var plikAudio: URL { FileManager.default.temporaryDirectory.appendingPathComponent("krok.m4a") }
    private var start = Date()
    private var ileNaPoczatku = 0
    private var zegar: Timer?
    private var odtwarzacz: AVAudioPlayer?

    init() {
        canvas.drawingPolicy = .pencilOnly
        canvas.backgroundColor = .clear
        canvas.isOpaque = false
        canvas.isScrollEnabled = false
        canvas.alwaysBounceVertical = false
        canvas.isUserInteractionEnabled = false
        canvas.overrideUserInterfaceStyle = .light   // atrament ma zostać ciemny także w trybie ciemnym
        ustawNarzedzie()
        if let p = Plik.wczytajProjekt(idZadania) { projekt = p }
    }

    var krok: Krok? { projekt.flatMap { k < $0.kroki.count ? $0.kroki[k] : nil } }
    var biezaceNagranie: Nagranie? { odgalezienie ? krok?.odg : krok?.nagranie }

    // MARK: płótno

    func ustawSzerokosc(_ w: CGFloat) {
        guard !nagrywa, w > 10, w.isFinite, abs(w - szerokosc) > 0.5 else { return }
        szerokosc = w
        ustawNarzedzie()
        odswiezKartke()
    }

    private func ustawNarzedzie() {
        canvas.tool = PKInkingTool(.pen, color: Paleta.kolory[kolor], width: Paleta.grubosci[grubosc] * skala)
    }

    /// ślady widoczne na kartce: wcześniejsze kroki i bieżące nagranie (kroku albo odgałęzienia)
    private func slady(do k: Int) -> [Slad] {
        guard let p = projekt else { return [] }
        return p.kroki.prefix(k).flatMap { $0.nagranie.slady }
    }

    func odswiezKartke() {
        var s = slady(do: k)
        if let n = biezaceNagranie { s += n.slady }
        pokaz(Konwersja.kreski(z: s))
    }

    private func pokaz(_ kreski: [PKStroke]) {
        let skal = CGAffineTransform(scaleX: skala, y: skala)
        canvas.drawing = PKDrawing(strokes: kreski).transformed(using: skal)
    }

    // MARK: projekt

    func wczytajWzorzec() async {
        komunikat = "Wczytuję zadanie \(idZadania)…"
        do {
            let p = try await Plik.wczytajWzorzec(idZadania)
            if let stary = projekt, stary.id == p.id, stary.kroki.contains(where: { $0.nagranie.maTresc }) {
                Plik.zapiszProjekt(stary, opis: "przed wczytaniem wzorca")
            }
            projekt = p; k = 0; odgalezienie = false
            Plik.zapiszProjekt(p, opis: nil)
            odswiezKartke()
            komunikat = "Wczytano zadanie \(p.id): \(p.kroki.count) kroków."
        } catch {
            komunikat = "Nie udało się wczytać zadania \(idZadania). Sprawdź połączenie z internetem i identyfikator."
        }
    }

    func przywroc(_ url: URL) {
        guard let d = try? Data(contentsOf: url), let p = try? JSONDecoder().decode(Projekt.self, from: d) else {
            komunikat = "Nie udało się odczytać kopii."; return
        }
        if let stary = projekt { Plik.zapiszProjekt(stary, opis: "przed przywróceniem kopii") }
        projekt = p; k = 0; odgalezienie = false
        Plik.zapiszProjekt(p, opis: nil)
        odswiezKartke()
        komunikat = "Przywrócono kopię."
    }

    func wybierz(krok i: Int, odgalezienie o: Bool = false) {
        guard !nagrywa else { return }
        zatrzymajPodglad()
        k = i; odgalezienie = o
        if o, projekt?.kroki[i].odgTytul == nil { projekt?.kroki[i].odgTytul = "Typowy błąd" }
        odswiezKartke()
    }

    // MARK: nagrywanie

    func zacznij() async {
        guard projekt != nil, !nagrywa else { return }
        zatrzymajPodglad()
        rejestrator = nil
        let zgoda = await AVAudioApplication.requestRecordPermission()
        if zgoda {
            do {
                let sesja = AVAudioSession.sharedInstance()
                try sesja.setCategory(.playAndRecord, mode: .spokenAudio, options: [.defaultToSpeaker, .allowBluetooth])
                try sesja.setActive(true)
                try? FileManager.default.removeItem(at: plikAudio)
                let ustawienia: [String: Any] = [
                    AVFormatIDKey: Int(kAudioFormatMPEG4AAC),
                    AVSampleRateKey: 22050,
                    AVNumberOfChannelsKey: 1,
                    AVEncoderBitRateKey: 32000,
                    AVEncoderAudioQualityKey: AVAudioQuality.medium.rawValue,
                ]
                rejestrator = try AVAudioRecorder(url: plikAudio, settings: ustawienia)
            } catch {
                rejestrator = nil
            }
        }
        if rejestrator == nil {
            komunikat = "Brak dostępu do mikrofonu. Nagrywam samo pismo (Ustawienia → Prywatność → Mikrofon)."
        }
        // kartka: wcześniejsze kroki, bez dotychczasowego nagrania bieżącego kroku
        let baza = Konwersja.kreski(z: slady(do: k))
        pokaz(baza)
        ileNaPoczatku = canvas.drawing.strokes.count
        canvas.undoManager?.removeAllActions()
        canvas.isUserInteractionEnabled = true
        start = Date()
        rejestrator?.record()
        nagrywa = true
        czas = 0
        if rejestrator != nil { komunikat = "Nagrywanie trwa. Pisz i mów; na koniec naciśnij „Zakończ”." }
        zegar = Timer.scheduledTimer(withTimeInterval: 0.25, repeats: true) { [weak self] _ in
            Task { @MainActor in
                guard let self, self.nagrywa else { return }
                self.czas = Date().timeIntervalSince(self.start)
            }
        }
    }

    func zakoncz() {
        guard nagrywa, var p = projekt else { return }
        zegar?.invalidate(); zegar = nil
        let dl = Int(Date().timeIntervalSince(start) * 1000)
        rejestrator?.stop()
        canvas.isUserInteractionEnabled = false
        let nowe = Array(canvas.drawing.strokes.dropFirst(ileNaPoczatku))
        var n = Nagranie()
        n.czas = dl
        n.slady = Konwersja.slady(z: nowe, skala: skala, start: start)
        if rejestrator != nil, let dane = try? Data(contentsOf: plikAudio), !dane.isEmpty {
            n.audio = "data:audio/mp4;base64," + dane.base64EncodedString()
        }
        rejestrator = nil
        if odgalezienie { p.kroki[k].odg = n } else { p.kroki[k].nagranie = n }
        projekt = p
        nagrywa = false
        let co = odgalezienie ? "odgałęzienia do kroku \(k + 1)" : "kroku \(k + 1)"
        Plik.zapiszProjekt(p, opis: "po nagraniu \(co)")
        odswiezKartke()
        komunikat = "Nagrano \(Self.mmss(Double(dl) / 1000)) \(n.audio == nil ? "bez głosu" : "z głosem"). Kopia zapisana na iPadzie."
    }

    func cofnijKreske() {
        guard nagrywa, canvas.drawing.strokes.count > ileNaPoczatku else { return }
        var d = canvas.drawing
        d.strokes.removeLast()
        canvas.drawing = d
    }

    // MARK: podgląd

    func podglad() {
        if odtwarza { zatrzymajPodglad(); return }
        guard let n = biezaceNagranie, n.maTresc else { komunikat = "Ten fragment nie ma jeszcze nagrania."; return }
        let baza = slady(do: k)
        if let a = n.audio, let i = a.range(of: "base64,"), let dane = Data(base64Encoded: String(a[i.upperBound...])) {
            try? AVAudioSession.sharedInstance().setCategory(.playback, mode: .spokenAudio)
            try? AVAudioSession.sharedInstance().setActive(true)
            odtwarzacz = try? AVAudioPlayer(data: dane)
            odtwarzacz?.play()
        }
        odtwarza = true
        let poczatek = Date()
        zegar = Timer.scheduledTimer(withTimeInterval: 1.0 / 30, repeats: true) { [weak self] _ in
            Task { @MainActor in
                guard let self, self.odtwarza else { return }
                let t: Int
                if let o = self.odtwarzacz, o.isPlaying { t = Int(o.currentTime * 1000) } else { t = Int(Date().timeIntervalSince(poczatek) * 1000) }
                self.pokaz(Konwersja.kreski(z: baza) + Konwersja.kreski(z: n.slady, doCzasu: t))
                if t >= n.czas && !(self.odtwarzacz?.isPlaying ?? false) { self.zatrzymajPodglad() }
            }
        }
    }

    func zatrzymajPodglad() {
        guard odtwarza else { return }
        zegar?.invalidate(); zegar = nil
        odtwarzacz?.stop(); odtwarzacz = nil
        odtwarza = false
        odswiezKartke()
    }

    // MARK: plik

    func plikDoUdostepnienia() -> URL? {
        guard let p = projekt else { return nil }
        return try? Plik.eksport(p)
    }

    static func mmss(_ s: TimeInterval) -> String {
        let c = Int(s)
        return "\(c / 60):" + String(format: "%02d", c % 60)
    }
}
