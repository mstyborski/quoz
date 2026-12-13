import PencilKit
import SwiftUI

@main
struct QMowioneApp: App {
    @StateObject private var studio = Studio()
    var body: some Scene {
        WindowGroup {
            Glowny().environmentObject(studio)
        }
    }
}

/// Płótno PencilKit (natywne pismo Apple Pencil: przewidywanie ruchu, nacisk, odrzucanie dłoni).
struct Plotno: UIViewRepresentable {
    let canvas: PKCanvasView
    func makeUIView(context: Context) -> PKCanvasView { canvas }
    func updateUIView(_ uiView: PKCanvasView, context: Context) {}
}

/// Kratka 5 mm pod płótnem
struct Kratka: View {
    var body: some View {
        Canvas { ctx, size in
            // przy pierwszym układzie rozmiar bywa zerowy; bez tej ochrony pętle poniżej nigdy by się nie skończyły
            guard size.width > 40, size.height > 0 else { return }
            let krok = size.width / 40
            var p = Path()
            var x: CGFloat = 0
            while x <= size.width { p.move(to: CGPoint(x: x, y: 0)); p.addLine(to: CGPoint(x: x, y: size.height)); x += krok }
            var y: CGFloat = 0
            while y <= size.height { p.move(to: CGPoint(x: 0, y: y)); p.addLine(to: CGPoint(x: size.width, y: y)); y += krok }
            ctx.stroke(p, with: .color(Color(red: 0, green: 0.45, blue: 0.7).opacity(0.13)), lineWidth: 1)
        }
        .background(Color(red: 1, green: 0.992, blue: 0.973))
    }
}

struct Glowny: View {
    @EnvironmentObject var s: Studio
    @State private var potwierdzNagranie = false
    @State private var pokazKopie = false
    @State private var plik: URL?

    var body: some View {
        GeometryReader { geo in
            HStack(alignment: .top, spacing: 16) {
                lewa
                    .frame(width: max(300, geo.size.width * 0.38))
                prawa
            }
            .padding(14)
        }
        .background(Color(.systemGroupedBackground))
        .confirmationDialog("Nowe nagranie zastąpi obecne. Obecne zostanie w kopiach na iPadzie.",
                            isPresented: $potwierdzNagranie, titleVisibility: .visible) {
            Button("Nagraj ponownie", role: .destructive) { Task { await s.zacznij() } }
            Button("Anuluj", role: .cancel) {}
        }
        .sheet(isPresented: $pokazKopie) { Kopie().environmentObject(s) }
        .task { if s.projekt == nil { await s.wczytajWzorzec() } }
    }

    // MARK: lewa kolumna – scenariusz

    private var lewa: some View {
        VStack(alignment: .leading, spacing: 12) {
            if let p = s.projekt, let k = s.krok {
                VStack(alignment: .leading, spacing: 10) {
                    Text(s.odgalezienie ? "Odgałęzienie do kroku \(s.k + 1)" : "Krok \(s.k + 1) z \(p.kroki.count)")
                        .font(.subheadline.weight(.semibold))
                        .foregroundStyle(s.nagrywa ? Color.orange : Color.accentColor)
                    if s.odgalezienie {
                        Text(k.odgTytul ?? "Typowy błąd").font(.title3.weight(.semibold))
                    } else {
                        Text(k.pytanie).font(.body).foregroundStyle(.secondary)
                    }
                    ScrollView {
                        Text((s.odgalezienie ? k.odgNapis : k.napis) ?? "")
                            .font(.system(size: s.nagrywa ? 30 : 24))
                            .lineSpacing(6)
                            .frame(maxWidth: .infinity, alignment: .leading)
                        if !s.odgalezienie && !k.zapis.isEmpty {
                            VStack(alignment: .leading, spacing: 4) {
                                ForEach(k.zapis, id: \.self) { Text($0).font(.system(.callout, design: .monospaced)) }
                            }
                            .padding(10)
                            .frame(maxWidth: .infinity, alignment: .leading)
                            .background(Color.accentColor.opacity(0.08), in: RoundedRectangle(cornerRadius: 10))
                        }
                    }
                }
                .padding(16)
                .frame(maxHeight: .infinity, alignment: .top)
                .background(s.nagrywa ? Color.orange.opacity(0.07) : Color(.systemBackground), in: RoundedRectangle(cornerRadius: 16))
                .overlay(alignment: .leading) {
                    Rectangle().fill(s.nagrywa ? Color.orange : Color.accentColor).frame(width: 4).padding(.vertical, 12)
                }

                if !s.nagrywa { wyborKroku(p) }
            } else {
                Text("Rozwiązanie mówione").font(.title2.weight(.semibold))
                Text("Wpisz identyfikator zadania i wczytaj jego kroki. Pytania, zapis i plan wypowiedzi przyjdą z Q Matury.")
                    .foregroundStyle(.secondary)
                Spacer()
            }
            if !s.nagrywa { zadanie }
        }
    }

    private func wyborKroku(_ p: Projekt) -> some View {
        VStack(alignment: .leading, spacing: 8) {
            ScrollView(.horizontal, showsIndicators: false) {
                HStack {
                    ForEach(p.kroki.indices, id: \.self) { i in
                        Button {
                            s.wybierz(krok: i)
                        } label: {
                            Text("Krok \(i + 1)" + (p.kroki[i].nagranie.maTresc ? " ●" : ""))
                        }
                        .buttonStyle(.bordered)
                        .tint(i == s.k && !s.odgalezienie ? Color.accentColor : Color.gray)
                    }
                }
            }
            Picker("Co nagrywam", selection: Binding(get: { s.odgalezienie }, set: { s.wybierz(krok: s.k, odgalezienie: $0) })) {
                Text("Krok").tag(false)
                Text("Odgałęzienie: typowy błąd").tag(true)
            }
            .pickerStyle(.segmented)
        }
    }

    private var zadanie: some View {
        HStack {
            TextField("Identyfikator zadania", text: $s.idZadania)
                .textFieldStyle(.roundedBorder)
                .autocorrectionDisabled()
                .textInputAutocapitalization(.characters)
                .frame(maxWidth: 200)
            Button("Wczytaj") { Task { await s.wczytajWzorzec() } }
                .buttonStyle(.bordered)
            Button("Kopie") { pokazKopie = true }
                .buttonStyle(.bordered)
        }
        .font(.callout)
    }

    // MARK: prawa kolumna – kartka

    private var prawa: some View {
        VStack(spacing: 10) {
            GeometryReader { g in
                let h = CGFloat(s.projekt?.wysokosc ?? 1100)
                let w = max(0, min(g.size.width, g.size.height * 1000 / h))
                ZStack {
                    Kratka()
                    Plotno(canvas: s.canvas)
                }
                .frame(width: w, height: w * h / 1000)
                .clipShape(RoundedRectangle(cornerRadius: 6))
                .shadow(color: .black.opacity(0.12), radius: 3, y: 1)
                .overlay(alignment: .topTrailing) {
                    if s.nagrywa {
                        Text("● Nagrywanie · \(Studio.mmss(s.czas))")
                            .font(.caption.weight(.bold)).foregroundStyle(.white)
                            .padding(.horizontal, 10).padding(.vertical, 4)
                            .background(Color.orange, in: Capsule()).padding(8)
                    }
                }
                .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .top)
                .onAppear { s.ustawSzerokosc(w) }
                .onChange(of: w) { _, nowa in s.ustawSzerokosc(nowa) }
            }
            narzedzia
            sterowanie
            if !s.komunikat.isEmpty {
                Text(s.komunikat).font(.footnote).foregroundStyle(.secondary).frame(maxWidth: .infinity, alignment: .leading)
            }
        }
    }

    private var narzedzia: some View {
        HStack(spacing: 10) {
            ForEach(Paleta.kolory.indices, id: \.self) { i in
                Circle().fill(Color(Paleta.kolory[i])).frame(width: 30, height: 30)
                    .overlay(Circle().stroke(Color.primary, lineWidth: s.kolor == i ? 3 : 0).padding(-3))
                    .onTapGesture { s.kolor = i }
                    .accessibilityLabel(Paleta.nazwy[i])
            }
            Picker("Linia", selection: $s.grubosc) {
                ForEach(Paleta.grubosci.indices, id: \.self) { Text("Linia: " + Paleta.nazwyGrubosci[$0]).tag($0) }
            }
            .pickerStyle(.menu)
            Button("Cofnij kreskę") { s.cofnijKreske() }.disabled(!s.nagrywa)
            Toggle("Pisz też palcem", isOn: $s.palcem).fixedSize()
            Spacer()
        }
        .font(.callout)
    }

    private var sterowanie: some View {
        HStack(spacing: 12) {
            if s.nagrywa {
                Button { s.zakoncz() } label: {
                    Label(s.odgalezienie ? "Zakończ odgałęzienie" : "Zakończ krok", systemImage: "stop.fill").frame(minWidth: 180)
                }
                .buttonStyle(.borderedProminent).tint(.orange).controlSize(.large)
            } else {
                Button {
                    if s.biezaceNagranie?.maTresc == true { potwierdzNagranie = true } else { Task { await s.zacznij() } }
                } label: {
                    let ma = s.biezaceNagranie?.maTresc == true
                    Label((ma ? "Nagraj ponownie " : "Nagraj ") + (s.odgalezienie ? "odgałęzienie" : "krok \(s.k + 1)"), systemImage: "record.circle")
                        .frame(minWidth: 180)
                }
                .buttonStyle(.borderedProminent).tint(.orange).controlSize(.large)
                .disabled(s.projekt == nil)
                Button(s.odtwarza ? "Zatrzymaj" : "Odsłuchaj") { s.podglad() }
                    .buttonStyle(.bordered).controlSize(.large)
                    .disabled(s.projekt == nil)
                Spacer()
                if s.projekt != nil {
                    Button {
                        plik = s.plikDoUdostepnienia()
                    } label: {
                        Label("Plik dla Q Matury", systemImage: "square.and.arrow.up")
                    }
                    .buttonStyle(.bordered).controlSize(.large)
                    .popover(item: Binding(get: { plik.map(PlikURL.init) }, set: { plik = $0?.url })) { p in
                        VStack(alignment: .leading, spacing: 12) {
                            Text("Plik mowione-\(s.projekt?.id ?? "").json").font(.headline)
                            Text("Zapisz go w Plikach albo prześlij w projekcie. W przeglądarce otwiera go „Wczytaj plik” w narzędziu do nagrywania, a stamtąd „Otwórz w odtwarzaczu”.")
                                .font(.callout).foregroundStyle(.secondary)
                            ShareLink(item: p.url) { Label("Udostępnij", systemImage: "square.and.arrow.up") }
                                .buttonStyle(.borderedProminent)
                        }
                        .padding(20).frame(width: 380)
                    }
                }
            }
        }
    }
}

struct PlikURL: Identifiable {
    let url: URL
    var id: String { url.path }
}

/// Kopie zapasowe zapisane na iPadzie (po każdym nagraniu i przed zmianą, której nie da się cofnąć)
struct Kopie: View {
    @EnvironmentObject var s: Studio
    @Environment(\.dismiss) private var zamknij
    var body: some View {
        NavigationStack {
            List {
                let lista = Plik.kopie(s.projekt?.id ?? s.idZadania)
                if lista.isEmpty { Text("Nie ma jeszcze żadnych kopii.").foregroundStyle(.secondary) }
                ForEach(lista, id: \.self) { u in
                    Button {
                        s.przywroc(u); zamknij()
                    } label: {
                        Text(u.lastPathComponent.replacingOccurrences(of: ".projekt.json", with: "").replacingOccurrences(of: "-", with: " "))
                    }
                }
            }
            .navigationTitle("Wcześniejsze wersje")
            .toolbar { ToolbarItem(placement: .cancellationAction) { Button("Zamknij") { zamknij() } } }
        }
    }
}
