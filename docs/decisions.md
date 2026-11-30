# Dziennik decyzji

Najnowsze na górze. Agent czyta ten plik przed propozycją zmiany i nie wraca do odrzuconych pomysłów bez nowego argumentu. Nowy wpis: data, decyzja, powód, skutek.

## 25.11.2026: D21, słownik pojęć (fala A, 3/4)

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D21 | **Słownik pojęć jako okno** otwierane ze stopki (nagłówek na telefonie jest zajęty, piąta zakładka nawigacji zajęta przez Kalendarz). **Definicja jest „potwierdzona” tylko wtedy, gdy ma cytat ze strony źródła pierwotnego i twierdzenie sprawdzane kodem.** Potwierdzone: PKB, szybki szacunek (Eurostat), Fed, FOMC (Fed), EBC (EBC), EDP (Eurostat), SAFE (Komisja Europejska). 12 haseł z makiety pozostaje „roboczych”. | Wcześniej żadna z 14 definicji nie była potwierdzona, a słownik pokazujący je jako pewne łamałby zasadę 8. | **Backlog haseł** (ostrzeżenia walidatora, zasada 7): UE, CPN, WIG20, MFW, UKMTO, PIE, GW, VAT, FOMO, IEA, IRENA, KE, PMI, GPW. Strony MFW, UKMTO i GPW blokowały pobranie, więc ich definicje czekają na źródło. **Poprawka własna:** twierdzenia o datach z kalendarza (D20) łamały kontrolę spójności (5 nowych znalezisk); `consistency.py` zna teraz pola `soon` i `def`. |

## 25.11.2026: D20, zakładka „Kalendarz” (fala A, 2/4)

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D20 | **Nowa zakładka „Kalendarz”** („Najbliższe 30 dni”), zasilana z `soon.events` (bez nowego pola z datą). **Termin trafia do kalendarza z oznaczeniem poziomu źródła** (pierwotne/wtórne); konkretna data bez źródła daje ostrzeżenie. Daty sprawdzone 25.11: EBC 16–17.12 oraz inflacja HICP 1.12 (szybki szacunek) i 17.12 (pełne dane) z kalendarzy EBC (poziom 1), Fed 8–9.12 (rejestr), RPP 1–2.12 (harmonogram za NBP, wtórne), GUS 30.11 (analizy.pl, wtórne). | Pozycja #3 z `docs/expansion-ideas.md`: znane daty uspokajają i pokazują „co może o tym zadecydować”. D19 dopuszcza nowe pozycje w nawigacji. | **Korekta danych:** węzły `bank` i `west` miały „grudzień” dla EBC (jest 16–17.12), a `west` tylko 17.12 jako „inflacja za listopad” (1.12 to szybki szacunek, 17.12 pełne dane). Strony NBP i GUS nie dały dat maszynowo, więc RPP i GUS są wtórne. Pozostałe wydarzenia z datą bez źródła to ostrzeżenia walidatora (backlog). |

## 30.11.2026: D35, pomiary włączone (GoatCounter, kod witryny od właściciela)

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D35 | W `analytics.json` wpisany `site: "woodshedsomali"` (konto GoatCounter właściciela). Skrypt `gc.zgo.at/count.js` ładuje się tylko przy skonfigurowanej witrynie i braku sprzeciwu (DNT, `#nietrack`); zasady i lista zdarzeń w `docs/analytics.md`. Test dymny podmienia skrypt i sygnały atrapą (offline) i sprawdza adres konta oraz to, że zdarzenia mają same nazwy, bez adresów i parametrów. | Właściciel podał kod witryny (30.11.2026) po przygotowaniu pomiarów w D28. | Po wdrożeniu odsłony i zdarzenia widać na pulpicie `woodshedsomali.goatcounter.com`. Do ręcznej weryfikacji po wdrożeniu: pojawia się odsłona i zdarzenia po kliknięciu zakładek. Małe liczby (poniżej ok. 30 wizyt) nie dają wniosków. |

## 30.11.2026: D34, aktualizacja danych z 30.11 i minione wydarzenia w kalendarzu

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D34 | (1) **Aktualizacja z 30.11:** inflacja CPI za listopad 3,1% r/r i −0,2% m/m (GUS, szybki szacunek), paliwa +10,1% r/r, PKB III kw. potwierdzony na +3,5% ze strukturą popytu (GUS, 30.11), Brent ok. 91 USD (Trading Economics, 30.11), WIG20 4 090 pkt (zamknięcie 27.11, BiznesRadar). Liczby GUS z tabel PDF mają dowody w `docs/evidence/2026-11-30-*.json`. (2) **Minione wydarzenia zostają w kalendarzu** (sekcja „Minęło”, 60 dni) z `affects` i `result` + `result_src`; minione bez wyniku to ostrzeżenie i widoczny napis. (3) `verify_claims.py` rozumie `index: true` (twierdzenie to zmiana w %, źródło podaje wskaźnik, np. 110,1 przy +10,1%). (4) Testy zależne od daty (`test_brent_is_medium`) liczą wiek danych względem ostatniej aktualizacji. | Cykl aktualizacji (R1) i prośba właściciela: wydarzenia, które minęły, mają zostać z kontekstem, żeby sprawdzać je z rzeczywistymi danymi. **Sprzeczność w źródle:** Trading Economics zawiera starszy tekst „29 listopada: 95,09 USD”, sprzeczny z notowaniem bieżącym (91,4) i opisem rynku; przyjęto notowanie bieżące. **Wyszukiwarka podała inflację 4,7%, co okazało się błędne** (pierwotny odczyt GUS: 3,1%); liczby bierzemy tylko ze stron źródeł. | Strona spójna z danymi z 30.11; kalendarz zachowuje historię i miejsce na wynik. WIG20 i Brent mają pewność „średnia” (agregatory poziomu 3). Do decyzji właściciela: czy zastąpić BiznesRadar danymi GPW, gdy dostępne maszynowo. |

## 26.11.2026: D33, mapa na telefonie startuje od prawej

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D33 | Po wejściu w zakładkę Mapa na wąskim ekranie (mapa szersza niż ekran) mapa jest przewinięta do prawej krawędzi (`tab()` w `70-tabs.js`). | Właściciel po sprawdzeniu na telefonie: najważniejsze elementy (powiększenie Polski, ropa, Ormuz, Ukraina, Chiny) mają być widoczne najpierw, a USA i Zachód Europy zostają po lewej. | Od razu widać łańcuch cen w Polsce i szlak ropy; USA i Zachód Europy po przesunięciu w lewo. Test dymny sprawdza położenie przewinięcia. |

## 26.11.2026: D32, nakładka mapy ma rozmiar podstawy, zakładki od góry

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D32 | (1) **Kontener dwóch warstw mapy (`.mapstack`) ma na wąskich ekranach `min-width:720px`**, tak jak SVG. (2) **Przełączenie zakładki przewija stronę na górę** (`tab()` w `70-tabs.js`), bez zapamiętywania miejsca. (3) Test dymny sprawdza, że nakładka i podstawa mają ten sam rozmiar i położenie. | Zrzut od właściciela z iPhone'a: trasa ropy nie dochodziła do Polski, a węzły PKB, Giełda i Dług leżały obok małej Polski zamiast w powiększeniu. Przyczyna to **mój błąd z D29**: nakładka z `width:100%` kurczyła się do szerokości ekranu (359 px), a podstawa miała 720 px, więc nakładka była o połowę mniejsza. „Droga ropy niepoprawna” zgłaszana dwukrotnie wynikała z tego, a nie z geometrii trasy (ta też była zła i poprawiona w D31). Test i zrzuty „po” z D29 tego nie wykryły, bo oglądałem zrzuty bez porównania położenia warstw. | Warstwy się pokrywają (sprawdzone w WebKit, ciemny motyw, 393 px). Przełączanie zakładek nie zostawia czytelnika w środku strony. |

## 26.11.2026: D31, mapa: prawdziwa przyczyna wolnego startu, trasa wzdłuż wybrzeży, wygaszanie wraca

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D31 | (1) **Tryb lekki wyłącza też filtry nałożone przez CSS** (`drop-shadow` na kafelkach i `url(#rough)` na `.pop`); wcześniej wyłączał tylko atrybut `filter`. (2) **Wygaszanie pozostałych węzłów po zaznaczeniu wraca** także na telefonie (cofnięcie części D30; właściciel je lubi, a po (1) nie jest już kosztowne). (3) **Trasa ropy przeliczona**: punkty pośrednie prowadzą wzdłuż wybrzeży (Morze Arabskie, Bab el-Mandeb, Morze Czerwone, Suez, Gibraltar, cieśniny duńskie), koniec w porcie Gdańsk. Sprawdzenie automatyczne względem linii lądu (Natural Earth, d3-geo): zostają wąskie cieśniny i kanał. Wpis w dzienniku korekt. (4) Nowy pomiar `tests/e2e/perf-tab.mjs` (pokazanie zakładki Mapa w WebKit, próg 400 ms, krok CI). | Zgłoszenie właściciela po D30: „ponad 1 sekunda na włączenie” i trasa nadal niepoprawna. Pomiar pokazał, że zakładka Mapa pokazywała się ok. 680 ms (emulacja na Macu, na telefonie więcej), a 13 węzłów z blur i feTurbulence odpowiadało za ok. 600 ms z tego. Poprzedni pomiar kliknięcia węzła nie obejmował pokazania zakładki, więc D30 mierzył nie to, co trzeba. | Pokazanie zakładki Mapa ok. 80 ms (było ok. 680), kliknięcie węzła ok. 40 ms (było ok. 300). **Nadal nie sprawdzone na prawdziwym iPhonie.** |

## 26.11.2026: D30, odznaczanie węzła, zamykanie okien poza nimi, koniec trasy ropy, lżejsza mapa

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D30 | (1) **Klik lub dotknięcie w puste miejsce mapy odznacza węzeł** i wraca do stanu początkowego (panel „Zacznij od ropy”, bez podświetlonych zależności, zamknięty panel na telefonie); to samo robi Esc, gdy nie ma otwartego okna. (2) **Wszystkie okna** (szczegóły, zmiany, metoda, słownik) zamykają się dotknięciem poza oknem; pomocnik `closeOnOutside` sprawdza położenie punktu, a nie `e.target`, i ustawia `closedby="any"`. (3) **Trasa ropy ma czytelny koniec**: punkt portu w Gdańsku i przerywany odcinek do pierścienia Polski (powiększenie). (4) **Tryb lekki nie wygasza węzłów** (opacity grup SVG kosztowało ok. połowy czasu reakcji w WebKit); zaznaczenie i powiązania pokazuje obrys w kolorze akcentu. | Zgłoszenie właściciela: na telefonie mapa wciąż za wolna, okno szczegółów nie zamykało się poza oknem, zaznaczonego kafelka nie dało się odkliknąć, a trasa ropy urywała się na brzegu morza. Na telefonie z otwartym panelem (75% wysokości) mapa jest całkiem zasłonięta, więc odznaczenie jest możliwe po zamknięciu panelu (✕). | Pomiar WebKit (emulacja iPhone'a): kliknięcie węzła ok. 300 ms, na poziomie podłogi pomiaru (wariant bez wygaszania i bez zależności daje to samo). **Nie sprawdzone na prawdziwym iPhonie.** Dalsze przyspieszenie (węzły jako osobne warstwy HTML) odłożone, bo emulacja nie pokazuje już różnicy. |

## 26.11.2026: D29, mapa nie zawiesza Safari: tryb lekki i dwie warstwy

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D29 | **Mapa jest renderowana w dwóch warstwach i ma „tryb lekki”.** (1) Statyczna część (morze, kontynenty, powiększenie Polski, podpisy) leży w osobnym SVG pod spodem, a nakładka z węzłami, zależnościami, trasą i animacjami jako jedyna jest przemalowywana. (2) **Tryb lekki** (Safari, małe i dotykowe ekrany, `prefers-reduced-motion`): bez filtrów SVG (`feTurbulence`, `feDisplacementMap`), bez nieskończonych animacji i statków. Na komputerach z Chrome/Firefox zostaje wygląd z „odręcznym” przesunięciem. (3) Wyrażenie regularne glosariusza bez `lookbehind` (starsze iPhone'y). | Zgłoszenie właściciela: na iPhonie (Safari) strona się zacina, nie da się przełączać menu, a Safari pisze „wielokrotnie wystąpił problem”, głównie na mapie. Pomiar w prawdziwym WebKit potwierdził: mapa miała **1–4 klatki/s** (także w Safari na Macu), każdy węzeł kosztował ok. 1,1 s, bo filtry i animacje wymuszały przemalowanie całego SVG (ok. 4 mln pikseli przy 3× DPR). **Test dymny w Chromium nie mógł tego wykryć** (luka w testach). | Po zmianie: **30 klatek/s w spoczynku i po kliknięciu, kliknięcie węzła ok. 0,3 s (było ok. 1,1 s)**. Dodany pomiar w WebKit (`tests/e2e/perf-webkit.mjs`, krok CI na razie nieblokujący) i asercje dwuwarstwowości oraz trybu lekkiego. **Nie sprawdzone na prawdziwym iPhonie** (to emulacja w WebKit na Macu, bez jego limitów pamięci). Utrata: na Safari i telefonach mapa nie ma „odręcznego” rozchwiania ani ruchu statków. |

## 26.11.2026: D28, pomiary (analityka) włączalne jednym kodem

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D28 | **Dodajemy podstawowe, prywatnościowe pomiary** (GoatCounter, bez cookies, bez danych osobowych, bez treści wpisywanych przez czytelnika). **To zmienia wcześniejsze „bez analityki”** (D18, `PLAN.md` §7). Pomiary są **domyślnie wyłączone** do czasu wpisania kodu konta w `src/data/analytics.json`; respektujemy „Nie śledź” i `#nietrack`; jawny opis w „Jak to sprawdzamy” i odnośnik „Prywatność” w stopce. Lista zdarzeń i zasady: `docs/analytics.md`. | Prośba właściciela po opublikowaniu posta o stronie: potrzebne główne pomiary, żeby wiedzieć, co jest używane, a co niejasne. | Narzędzie wymaga konta, którego nie mogę założyć za właściciela, więc włączenie to jeden kod. Pomiary nie są celem strony i nie wolno optymalizować pod czas ani liczbę kliknięć. Opis prywatności nie jest poradą prawną. |

## 26.11.2026: D27, aktualizacja danych o ropie i dowody z archiwum dla zmiennych źródeł

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D27 | **Aktualizacja 26.11 (R1):** Brent ok. 95 USD (wcześniej ok. 90 z 24.11) z przeliczeniem wszystkich liczb pochodnych z jednego źródła (od 27.10: ok. −17%, od lutego: ok. +40%, różnice w USD: ok. 19 i ok. 27) w węźle, wykresach, newsach, ramce na Start i karcie w zakładce Polska; nowy wpis w dzienniku zmian (tylko ropa, pozostałe liczby mają przy sobie daty). **Twierdzenia o zmiennych źródłach (R3) sprawdzamy względem dowodu z archiwum** (`snapshot` w `claims.json` wskazuje plik w `docs/evidence/`), a nie strony na żywo, która zmienia się codziennie. | Weryfikator zgłosił rozbieżność: strona notowań pokazywała już ok. 95 USD, a aplikacja ok. 90. Dane starzały się bez regularnej aktualizacji (roadmap R1, R2). Liczba w aplikacji jest wciąż z serwisu notowań (poziom 3, D14), więc **nie spełnia jeszcze standardu zaufanych źródeł** z `topics-research.md` (EIA ma opóźnienie ok. 7 dni). | Po aktualizacji: 35 potwierdzonych, 0 rozbieżnych. Testy zależne od daty biorą ją teraz z najnowszego wpisu dziennika zmian. **Nie zrobione:** regularny cykl aktualizacji (R2) i inne dzienne liczby (WIG20 z 23.11 ma datę przy sobie). |

## 25.11.2026: D26, zakładka Newsy: ścieżka edukacyjna, humor na początku, skaner schowany

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D26 | **Newsy mają ścieżkę w sześciu krokach: Zobacz (podkręcone nagłówki i co naprawdę znaczą) → Rozpoznaj (sztuczki) → Sprawdź (pięć pytań) → Zrozum (badania, koszt klikania) → Odtrutka (dobre wiadomości) → Źródła i zasady.** Każdy krok ma ten sam schemat (etykieta kroku, tytuł, jednozdaniowy wstęp, treść), a u góry jest nawigacja po krokach. **Karta nagłówka zaczyna się od humoru** (podkręcony nagłówek, jak „Nagłówek dnia” na Start), potem parodiowany oryginał z technikami, potem to, co naprawdę znaczy (w trybie zgadywania ukryte). **„Pięć pytań, zanim klikniesz” stoi przed „Ile Cię to kosztuje”** (krok 3 przed krokiem 4), bo ma dużą wartość praktyczną. **Skaner nagłówków jest schowany** do czasu naprawy (`docs/backlog.md`, B1). Notka o braku listy serwisów przeniesiona z początku do ostatniego kroku. | Uwagi właściciela: najpierw humor, jak na Start; przearanżować tak, żeby miało sens edukacyjny i spójność układu; pięć pytań przed kosztem; skaner nie działa. | Naprawiony też błąd karuzeli: ostatni wpis nie mógł stanąć przy lewej krawędzi (brak miejsca za nim), licznik cofał się i trzeba było klikać dwa razy. Link na Start „Sprawdź nagłówek w skanerze” zastąpiony „Zobacz więcej sztuczek”. Walidator ignoruje odnośniki wewnątrz strony (#…) w sekcji źródeł. **Przełącznik Podstawy/Więcej jest widoczny tylko na Start i Mapie**, bo tylko tam coś zmienia (zgłoszenie właściciela: był widoczny wszędzie). |

## 25.11.2026: D25, mapa: klik zaznacza węzeł i pokazuje zależności (M0)

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D25 | **Kliknięcie węzła na mapie zaznacza go, podświetla jego zależności (`links.json`) i pokazuje je w panelu; okno szczegółów otwiera przycisk „Szczegóły i wykresy”.** Na komputerze oznacza to **zmianę dotychczasowego zachowania** (klik otwierał okno modalne, które zasłaniało mapę). Odpowiedzi na Q1–Q4 z `docs/map-backlog.md`: tak (widok „Codzienność”, kolejność M0 → M1 → M2, tematy wrażliwe z neutralnym tonem, PO uruchamiany ręcznie). | Uwaga właściciela: mapa ma być interaktywna i pokazywać zależności klikniętego węzła; modal uniemożliwiał to na komputerze. | 16 krawędzi dla 13 węzłów, każda z cytatem w treści węzła sprawdzanym kodem. „Dług publiczny” nie ma jeszcze zależności (brak cytowalnego bezpośredniego związku; ostrzeżenie walidatora). Do zrobienia: „Pokaż 2 kroki” (M0-4), zewnętrzne źródła mechanizmów (M0-6), widok „Codzienność” (M1-0). |

## 25.11.2026: D24, zakładka Newsy: „jeden wpis naraz” zamiast karuzeli

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D24 | **Newsy pokazują grupy kart po jednym wpisie naraz (FocusPager), nie klasyczną karuzelę.** Wybór po przeglądzie wytycznych: klasyczne karuzele z automatycznym przewijaniem są pomijane przez użytkowników i wymagają wstrzymania (WCAG 2.2.2), gest przeciągania wymaga przycisków jako alternatywy (WCAG 2.5.1), a dostęp „po kolei” jest nieefektywny przy ośmiu pozycjach ([NN/g](https://www.nngroup.com/articles/mobile-carousels/), [WebAIM](https://webaim.org/techniques/carousels/), [Smashing Magazine](https://www.smashingmagazine.com/2022/04/designing-better-carousel-ux)). Dlatego: bez automatu, z przyciskami i licznikiem, z przygaszonym skrajem następnej karty, z przełącznikiem „Pokaż wszystkie” (bezpośredni dostęp) i dużymi przyciskami „Następny” pod kartą (naturalne „kliknij dalej”). | Uwaga właściciela: czytelnik ma skupić się na jednym wpisie i kliknąć dalej, jeśli go to zainteresuje. Strona Newsy miała na telefonie 17 504 px; po zmianie ok. 6 600 px. | Zastosowane do 6 grup (8 par nagłówków, 4 koszty, 6 dobrych wiadomości, 8 sztuczek, 5 badań, 5 pytań). NN/g zaleca, by użytkownik dotarł do końca w 3–4 krokach, więc dla grup po 8 jest przełącznik „Pokaż wszystkie” i licznik pozycji. |

## 25.11.2026: D23, kalendarz: „na co może wpłynąć” i wpisy bez daty w rodzajach

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D23 | **Wydarzenie w kalendarzu ma opis skutku** (`affects`, tryb przypuszczający, tylko skutek bezpośredni, bez prognoz) **ze źródłem mechanizmu** (`affects_src`); mechanizmy są potwierdzone cytatami ze stron EBC i Fed (wyższe stopy zniechęcają do kredytów, stopy mogą zmieniać ceny akcji i kurs waluty, stopa Fed określa koszt kredytu krótkoterminowego, zadaniem EBC jest stabilność cen) i sprawdzane kodem. **Wpisy bez konkretnej daty** są podzielone na 4 rodzaje i mają samowystarczalne teksty oraz „Dotyczy: …”. | Uwagi właściciela: brakowało informacji, na co wydarzenie może wpłynąć, a tabela „Bez konkretnej daty” była niezrozumiała bez kontekstu. | **Własny błąd:** pierwsza wersja scalała różne wpisy po 22 znakach tekstu (znikały m.in. dane o handlu zagranicznym Chin), a klasa `.foot` kolidowała z istniejącą; poprawione i objęte testem. Opisy skutków dla RPP odwołują się do mechanizmu opisanego przez EBC (ogólny dla banków centralnych), bo strona NBP nie dała się pobrać. |

## 25.11.2026: D22, mapa z zależnościami i rozbudowa o codzienne tematy (plan)

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D22 | **Mapa ma pokazywać zależności klikniętego węzła i rosnąć o codzienne tematy** (dom, jedzenie, usługi, auta, kredyty i pożyczki, praca). Wdrażaniem zarządza nowy agent **`product-owner-mapy`** (`.claude/agents/`), backlog w `docs/map-backlog.md`. **Zależności są danymi (`links.json`), zapisujemy tylko krawędzie bezpośrednie**, ścieżki wielokrokowe liczy kod. Proponowane (do potwierdzenia przez właściciela, pytania Q1-Q4): osobny widok „Codzienność”, kolejność fal M0 (zależności dla 13 węzłów), M1 (dom i kredyty), M2 (jedzenie), tematy wrażliwe z neutralnym tonem (D19), PO uruchamiany ręcznie. | Dziś zależności są tylko w grafice, więc nie da się ich podświetlić ani sprawdzić kodem. Research: GUS (CPI według grup, ceny detaliczne), NBP (MIR), MRiRW (ZSRIR) dają dane pierwotne dla większości tematów. Szczegóły: `docs/map-expansion.md`. | Nic nie jest jeszcze zbudowane. Pierwsza pozycja backlogu (M0-1) czeka na Q1-Q4. |

## 25.11.2026: D18 i D19, kierunek rozbudowy i nowe grupy tematów

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D19 | **Nowe tematy (nieruchomości, ziemia, woda i pogoda) wchodzą jako osobne grupy w nawigacji obok łańcucha cen** (np. „Dom i pieniądze”, „Woda i pogoda”), nie jako kolejne węzły łańcucha. **Woda i susza wchodzą na równi z innymi tematami.** Zasada ogólna (właściciel, 25.11.2026): **ton strony się nie zmienia (neutralny, kierunek, skala, kontekst, okres odniesienia), a „ryzyko alarmowego odbioru” liczby nie jest powodem, żeby o niej nie mówić.** Zamiast pomijać, pokazujemy liczbę z kontekstem i definicją. **IMGW jest pilotażem danych odświeżanych automatycznie** (domyślne rozstrzygnięcie 25.11.2026, gdy właściciel nie ocenił tematu): pobieranie w workflow w czasie budowania (nie na żywo w przeglądarce), archiwizacja dowodu, kilka wybranych stacji. Warunek startu: przeczytany regulamin IMGW i ustalone definicje pól (np. od kiedy liczy się `suma_opadu`). Przy zakazie w regulaminie wracamy do danych ręcznych. Właściciel może to zmienić. | Nieruchomości łączą się bezpośrednio ze stopami i płacami, a woda i opady mają z cenami żywności dwa przejścia (test sensu: „graniczne”). Szczegóły: `docs/data-topics.md`. | Przed budową grup: krótka decyzja o układzie nawigacji, sprawdzenie licencji i dostępu (NBP, GUS, IMGW), zgodnie z `docs/data-topics.md` pkt 8. |
| D18 | **Rozbudowa idzie według `docs/expansion-ideas.md`, zaczynamy od fali A** (Jak to sprawdzamy + dziennik korekt, kalendarz 30 dni, słownik pojęć, tryb spokojny i dostępność). **Opinia odbiorców: zwykły feedback** (np. zwykły formularz lub kontakt z pytaniem otwartym), bez analityki zaangażowania i bez śledzenia. Dziennik korekt publikujemy jawnie (rekomendacja, do potwierdzenia). **Tryb nauczyciela: bez decyzji, odłożony.** | Badania: unikanie newsów wynika głównie z braku zaufania, więc przejrzystość najtaniej podnosi wartość. Właściciel wybrał zwykły feedback zamiast miar odbioru. | Fala B i C po fali A. Formę feedbacku (kanał, treść pytania) ustalamy przy wdrożeniu, bez zbierania danych bez zgody odbiorcy. |

## 24.11.2026 (faza 0): D17, weryfikacja treści bez udziału właściciela

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D17 | **Treści (liczby, twierdzenia, pytania, teksty) mają być weryfikowalne automatycznie, z dowodem, bez udziału właściciela.** Trzy warstwy: kod (rejestr twierdzeń, weryfikacja ze źródłem, spójność plików, język atrybucji), niezależny agent z rubryką (`weryfikator-faktow`, `redaktor`) i człowiek tylko dla decyzji wartościowych, niezgodnych źródeł pierwotnych, niskiej pewności agenta lub źródeł niedostępnych automatycznie. Projekt: `docs/verification.md`. **Priorytet: wyłapywanie treści naciąganych lub bez większego sensu** („test sensu”: powiązanie uzasadnialne jednym zdaniem bez dodatkowych założeń; jednoznacznie naciągane agent odrzuca sam), a **przy większej niejasności decyzja trafia do właściciela** z propozycją i uzasadnieniem. Zastosowanie od razu: pytanie PKB zamienione na „Czy miejsce, w którym pracujesz, ostatnio się rozwija?”, pytanie przy długu usunięte (kryterium R1, powiązanie z liczbą). | Dotąd niezgodności w danych (np. „rynek oczekiwał +3,6%”, +3,9% vs +4,1%) wychodziły przy ręcznym przeglądzie. Właściciel nie ma być ostatnią linią obrony jakości. | Faza V1–V4 w `docs/verification.md`, rubryka R1–R6 dla pytań, złoty zbiór do kalibracji agentów. |

## 24.11.2026 (faza 0): D16, pytanie „Dla Ciebie” jest opcjonalne

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D16 | Pole `soon.question` jest **opcjonalne**. Węzeł `ukraine` zostaje **bez pytania**, dopóki nie pojawi się dobre. | Pytanie „Czy w Twojej okolicy mieszkają osoby z Ukrainy?” dotyka wojny i uchodźców (zasada „szanuj temat wojny”). Lepszy brak pytania niż pytanie na siłę. | Walidator nie wymaga pola (jeśli jest, sprawdza T7), test zaktualizowany, `question` usunięte z `ukraine` w `steps.json`, opis w `content-model.md` i `components.md`. |

## 24.11.2026 (faza 0): D15, kontekst liczby i skróty z definicją

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D15 | Dwa nowe bloki na poziomie „Więcej”: **„Czego ta liczba nie mówi”** (1–3 zdania o granicy wskaźnika, z definicji albo z danych aplikacji) i **„Spójrz też na”** (2–3 wskaźniki, które aplikacja już ma, każdy prowadzi do swojego węzła; to różne miary, więc nie leżą na jednej skali). Pierwszy przykład: PKB obok płac realnych i deficytu. **Własnego wskaźnika zbiorczego nie budujemy.** Drugi element: **każdy skrót i termin fachowy w tekście jest klikalny** i ma definicję w jednym zdaniu (pierwsze wystąpienie w bloku), z jednego glosariusza ze źródłem. | PKB mierzy wartość wytworzoną i sprzedaną, a nie to, czy ktoś zyskał ani ile wzrost kosztował. Laik nie zna skrótów (r/r, pp, CPI, GUS, PKB). Własny wskaźnik zbiorczy miałby subiektywną metodologię, której nie da się obronić. | Pola `limits` i `also` w węzłach, plik `src/data/terms.json`, komponenty `LimitsBlock`, `AlsoBlock`, `GlossaryTerm`, zasady I7 i A5. Makieta: sekcja 5 w `docs/design/mockups`. Dane i implementacja dopiero po scaleniu W3 (fala 2), bo W3 edytuje `steps.json`. |

## 24.11.2026 (faza 0): D14, miara ceny ropy Brent (opcja C)

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D14 | **Kafelek i wykres 2026 zostają w mierze ICE (kontrakt terminowy), jawnie podpisanej. EIA (cena spot, źródło pierwotne) jest odniesieniem.** Wykres słupkowy podpisuje średnie roczne jako spot EIA, a ostatni słupek jako „(ICE)". Węzeł ropy dostał fakt z EIA (92,94 USD z 17.11 wobec 92,6 USD kontraktu z 23.11, różnice w kryzysie do ok. 26 USD). | Porównanie z EIA pokazało, że dane 2026 to kontrakt ICE, a średnie 2021–2024 to spot EIA (zgodne co do 0,04 USD), więc wykres mieszał miary. ICE to liczba znana z mediów i aktualna „dziś”, a EIA ma ok. tygodnia opóźnienia. | `steps.json` (podpis miary, dodatkowy fakt), `charts.json` (podpisy), EIA na liście „Źródła” w szablonie. Wskaźnik pewności Brenta zostaje „Średni” (kontrakt giełdowy z mediów). |

Świadome decyzje wykonawcze przy D14:
- **Nie zmieniono „ok. 90 USD" na „ok. 93 USD".** Zmiana wymagałaby poprawienia „ok. 30% więcej niż w lutym" (93 / 68 to ok. +37%) i kopii liczb w `news.json` i `problems.json`. Do osobnej decyzji.
- **Nie dodano wpisu do `changelog.json`.** Aplikacja bierze „ostatnią aktualizację" z pierwszego wpisu (`LAST = CL[0]`): z niego liczy kropki przy węzłach i przycisk „Co się zmieniło". Nowy wpis z jedną zmianą zastąpiłby w interfejsie dzisiejszą listę 10 zmian. Żadna wartość liczbowa się nie zmieniła (doprecyzowano opis miary i dodano fakt), więc wpis nie jest wymagany. Zasadę dopisano do `CLAUDE.md`.

## 24.11.2026 (po zamknięciu U): D13, prostszy blok „Co może o tym zadecydować”

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D13 | **Zastępuje blok z D12.** Zamiast „Do własnych wniosków” (perspektywy, pytanie, zaproszenie) jest **„Co może o tym zadecydować”**: lista najbliższych wydarzeń z datą (lub „bez terminu”) i jedno łatwe pytanie **„Dla Ciebie”**, na które laik odpowie z głowy w 3 sekundy. „Obserwuj” na poziomie Podstawy to najważniejsze z tych wydarzeń. | Poprzedni blok był zbyt wyrafinowany. Pytanie „jak Twoja sytuacja wypada na tle średniej” jest za trudne dla laika. Odrzucone też: blok „Z perspektywą” z otuchą i „Zdaniem na dziś” (za dużo kombinowania). | Pola `soon.events[]` i `soon.question` zamiast `own`. Zaktualizowane: makiety, `principles.md` (T7), `components.md` (`SoonBlock`), `content-model.md` (+ pomysł kalendarza z `cadence`), `content-strategy.md` (T4), `CLAUDE.md`. **Potwierdzone przez właściciela („lekko, przyjemnie i praktycznie”), uznajemy za zamrożone: nie przerabiać bez nowego argumentu.** |

## 24.11.2026 (po zamknięciu U): D12, zaproszenie zamiast nakłaniania

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D12 | ~~**Zastępuje blok „Na co masz wpływ” z D11.** Nowy blok **„Do własnych wniosków”** (poziom Więcej): 2–3 perspektywy sytuacji jako opis („Dla kierowcy…”), jedno otwarte pytanie do czytelnika i najwyżej jedno opcjonalne zaproszenie („Jeśli chcesz, przelicz to na własne wydatki”). Zasada T7: zaproszenie, nie nakaz.~~ **Zastąpione przez D13** (zasada T7 zostaje). | Poprzedni blok powtarzał fakty pod nagłówkiem obiecującym sprawczość, a wersja „W praktyce / Sprawdź u siebie” skłaniała do działania, co męczy. Chodzi o łagodny kontekst i własne interpretacje, nie o wskazówki. | Pola `own.perspectives[]`, `own.question`, `own.invite` zamiast `can[]`. Zaktualizowane: makiety, `principles.md` (T3, T7), `components.md` (`OwnBlock`), `content-model.md`, `content-strategy.md` (T4), `CLAUDE.md`. |

## 24.11.2026 (po zamknięciu U): D11, wycofanie etykiet wpływu

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D11 | **Zastępuje D6.** Zamiast etykiet „Mam wpływ / Częściowo / Nie mam wpływu” są: **„Decyduje”** (kto kształtuje wartość), **„Dotyczy”** (kogo), **„Obserwuj”** (tylko z konkretem, bez powtarzania „Decyduje”) i blok „Na co masz wpływ” rozpisany na sytuacje (ten blok zastąpiony przez D12). | Etykieta oceniała czytelnika i nie pasowała do różnych grup (kierowca, kredytobiorca, przedsiębiorca). „Nie mam wpływu” brzmiało fatalistycznie, „Częściowo” było mgliste. | Pola `decides`, `concerns`, `watch` (zamiast `influence`; blok `can[]` zastąpiony w D12). Później opcjonalny „Mój profil”. |

## 24.11.2026: zamknięcie fazy U (UX/UI)

Zatwierdzone przez właściciela na podstawie makiet `docs/design/mockups/index.html` (wersja 1.0). Pakiet: `docs/design/` (zasady, architektura informacji, tokeny, komponenty, wzorce, model treści).

| # | Decyzja | Powód | Skutek |
|---|---|---|---|
| D1 | Kierunek **„Mapa + warstwy”**: mapa zostaje kręgosłupem, treść ma poziomy głębokości. | Mapa dobrze pokazuje zależności i jest lubiana. | Zakładki Start, Mapa, Newsy, Polska. |
| D2 | **Start** jest pierwszą zakładką („Dziś w 60 sekund”). Wariant B (mapa na otwarciu z paskiem „Dziś”) odrzucony jako domyślny, ale zostaje w makietach. | Start odpowiada „co się dzieje?” zanim ktoś otworzy mapę. | Komponenty Start zgodnie z `patterns.md`. |
| D3 | Poziomy treści: na start **dwa** (Podstawy, Więcej). Szczegóły i Ekspert później. | Prostota pierwszej wersji. | Pole `level` w danych od razu dopuszcza 1–4. |
| D4 | Zakładka **„Uczę się”** po ustabilizowaniu Startu i Mapy. | Nie rozpraszać pierwszej wersji. | Nie ma jej w nawigacji v1. |
| D5 | **Brak „dobrych” i „złych” wiadomości.** Pokazujemy, że to ton autora lub sposób wywołania emocji (ramowanie). | Etykiety oceniają fakty i bywają narzędziem manipulacji. | Karta „Ta sama liczba, dwa nagłówki”. Do przepisania: `good.json`, `news.json` (`pos`/`neg`), sekcja „Odtrutka”. |
| D6 | ~~Dawna skala wagi zastąpiona etykietami wpływu (Mam wpływ / Częściowo / Nie mam wpływu).~~ **Zastąpione przez D11.** Zostaje z D6: skala Tło / Obserwuj / Działaj jest wycofana, „Obserwuj” z konkretem. | Waga mieszała wpływ z nastrojem. | Patrz D11. |
| D7 | **Wskaźnik pewności danych** przy każdej liczbie (Wysoka / Średnia / Niska, cztery czynniki), liczony skryptem z rejestru źródeł. | Powtarzalność i sprawdzalność, uczciwość wobec rozbieżności źródeł. | `sources.json`, `scripts/confidence.py` w fazie 0. |
| D8 | **Nagłówek dnia**: tytułem jest absurdalna parodia (`abs`), pod nią klikbajt (`h`), odzwierciedlenie (`e`, `i`) i „Po ludzku” (`calm`). Bez przycisku „Podkręć”. | Humor ma uczyć rozpoznawać klikbajt. | Zasady humoru w `principles.md` (T4). |
| D9 | **Tokeny** w `docs/design/tokens.json` jako jedyne źródło prawdy. Dodany `--oil-ink` dla tekstu w kolorze energii (kontrast AA). Kontrast sprawdza `tokens.py check`. | Skalowalność i spójność. | design-lint w fazie 0 egzekwuje użycie tokenów. |
| D10 | Szczegóły węzła na telefonie w **dolnym panelu**, nie w oknie modalnym. | Mapa zostaje widoczna, strefa kciuka. | `NodePanel`. |

### Otwarte uwagi (do obserwacji w fazach budowy, nie blokują zamknięcia U)

- ~~Ton etykiet „Częściowo” i „Nie mam wpływu”~~: rozstrzygnięte w D11. Do sprawdzenia na odbiorcach: czy „Decyduje / Dotyczy” i „Co może o tym zadecydować” są zrozumiałe i trafiają do różnych grup, oraz czy pytanie „Dla Ciebie” nie jest uciążliwe.
- Poziom absurdu w parodiach (`abs`): część jest surrealistyczna (np. „PKB wyrósł z domu i nie odbiera telefonu”). Do potwierdzenia, czy to docelowy ton.
- Test z kilkoma osobami z grupy docelowej (zaplanowany w fazie U) nie został jeszcze przeprowadzony. Do wykonania na pierwszej działającej wersji Startu.
- Makiety sprawdzone w jasnym i ciemnym motywie na szerokościach od ok. 500 do 1280 px. Realne 360–390 px do sprawdzenia na urządzeniu lub w DevTools przy budowie.

### Do poprawy przy migracji danych (faza 0)

- Brent: dwie wartości w danych (ok. 90 USD i 92,6 USD): **korekta 25.11.2026 (poprawia ocenę z D14)**. Wyjaśnienie „zaokrąglenie” było błędne: Trading Economics podaje 24.11 = 90,99 USD (+1,81% d/d), czyli 23.11 ok. 89,4 USD, więc „ok. 90” jest poprawne, a **92,6 przypisane do 23.11 było nieaktualne**. Poprawione: ostatni słupek i punkt wykresu 2026 (24.11: 91,0), tekst faktu z EIA, nowe źródło `tradingeconomics-brent` (poziom 3, strona zmienna, dowód w `docs/evidence/2026-11-25-brent-tradingeconomics.json`).
- Dziennik zmian: w najnowszym wpisie poprawiono notatkę przy inflacji (usunięto fałszywe „Niżej niż oczekiwane 3,7%”, bo 3,7% to średnia z trzech odczytów). Wpis `sun` „+3,9% (II kw.)” zostaje: aplikacja 28.10 faktycznie pokazywała +3,9%.
- **Niezgodności znalezione przez W3 (szczegóły w `docs/node-fields-review.md`, sekcja 5), do decyzji redaktora:**
  - `sun.f` oraz `news.json`: „rynek oczekiwał +3,6% r/r": w źródłach +3,6% to wzrost wyrównany sezonowo, nie konsensus rynku (prawdopodobna pomyłka, **treść widoczna na żywej stronie**);
  - PKB II kwartału: `steps.json` +4,1%, ale `changelog.json` +3,9%; jedna z wartości jest błędna lub dotyczy innego szacunku;
  - `west.f`: wartości dla Niemiec, Francji i Włoch w III kwartale niezweryfikowane;
  - `debt.mc`: „plan 2026 i 2027": 7,1% potwierdzone tylko dla 2026 r.;
  - deficyt 2025: 7,3% (GUS) vs 7,2% (Eurostat, po rewizji);
  - `worker.m` (+2,4% realnie): prosta różnica płac i CPI daje 2,5–2,6 pp, więc Finwire użył innej deflacji;
  - `tree.mc`: „od początku roku ok. +31%" wymaga przeliczenia (WNP: +26% do 20.11);
  - `ukraine.m`: 4,8% PKB (Pułaski) vs 4,81% (FZZ), dwie wartości jednego wskaźnika.
- ~~Pytanie „Dla Ciebie” przy węźle `ukraine`~~: rozstrzygnięte w D16 (bez pytania).
- Etykieta „Reuters” prowadzi do domeny `daily-sun.com`.
- Źródła poziomu 3 przy kluczowych liczbach (do zastąpienia pierwotnymi, gdzie się da).

## 25.11.2026: przegląd PR #1 i poprawki przed scaleniem

- **Poprawione:** nagłówek o inflacji w `news.json` („niżej niż oczekiwano”, „Rynek liczył na 3,7%”): źródło (Finwire) podaje 3,7% jako średnią z trzech ostatnich odczytów, a nie oczekiwanie rynku. Przepisane na „niżej niż we wrześniu” (4,1%). Starsza notatka w `changelog.json` („Niżej niż oczekiwane 3,7%”) to historia i nie jest edytowana, ale ma ten sam błąd.
- **Otwarte:** liczba główna Brenta „ok. 90 USD (23–24.11)” nie ma w rejestrze źródła, które by ją potwierdzało (`verify_claims.py`: rozbieżne). `tvn24-ropa-2-11` to artykuł z 2.11 (ok. 110 USD). Wyszukiwanie nie dało wiarygodnego źródła. Do uzupełnienia (np. strona z notowaniem ICE z 23–24.11).
- **Poprawione narzędzia:** panel węzła na telefonie nie zasłania już listy kroków (odstęp pod panelem), a `verify_claims.py` toleruje zaokrąglenia do precyzji wartości i grupy tysięcy (4170,92 → 4171). Po poprawkach: 16 potwierdzonych, 8 niedostępnych (blokady), 1 rozbieżne (Brent).
