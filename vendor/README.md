# Biblioteki zewnętrzne (kopie lokalne)

Trzymane w repozytorium zamiast ładowania z CDN: strona nie zależy od cudzych serwerów (podmiana pliku na CDN nie wykona
się w QUOZ), działa po przeniesieniu na własny hosting i nie przekazuje adresów stron osobom trzecim.

| Plik | Wersja | Źródło (npm) | Licencja |
|---|---|---|---|
| `katex/` (katex.min.js, katex.min.css, contrib/auto-render.min.js, fonts/*.woff2) | 0.16.11 | `katex@0.16.11` | MIT |
| `marked.min.js` | 12.0.2 | `marked@12.0.2` | MIT |
| `qrcode.min.js` | 1.0.0 | `qrcodejs@1.0.0` | MIT |
| `perfect-freehand.js` (kształt kreski pióra w rozwiązaniach mówionych Q Matury; CJS opakowany jako `window.perfectFreehand`) | 1.2.3 | `perfect-freehand@1.2.3` | MIT |
| `pdfjs/` (pdf.min.mjs, pdf.worker.min.mjs; w panelu Q Koła zamienia PDF slajdów na obrazy, tylko pliki prowadzącego, `isEvalSupported: false`) | 4.10.38 | `pdfjs-dist@4.10.38` | Apache-2.0 |
| `fonts/cmu-serif/` (CMU Serif, krój tekstu kart Q Fiszek, ten sam rysunek co wzory KaTeX; wycinek znaków: łacina z polskimi literami, greka, interpunkcja, symbole; `pyftsubset` do WOFF2) | 0.1.3 | `computer-modern@0.1.3` | SIL OFL 1.1 |
| `xlsx.full.min.js` (eksport XLSX; tylko zapis plików, nie wczytywanie cudzych) | 0.18.5 | `xlsx@0.18.5` | Apache-2.0 |

Czcionki KaTeX: tylko WOFF2 (obsługują je wszystkie współczesne przeglądarki). Aktualizacja: `npm pack <pakiet>@<wersja>`,
podmiana plików i wpis w tej tabeli.
