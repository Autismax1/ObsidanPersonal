%% 3(a) Signal s = s1 + s2, Spektrum

% Annahme: Blatt schreibt F2 = 2·F0, gemeint ist F2 = 2·F1 = 30 Hz

fa = 300; T = 1/fa;

F1 = 15; F2 = 2*F1;

t = 0:T:0.3-T; % [0, 0.3) -> 90 Abtastwerte

s1 = sin(2*pi*F1*t);

s2 = sin(2*pi*F2*t);

s = s1 + s2;

figure;

plot(t, s, '-x'); grid on

title('Signal s = s_1 + s_2'); xlabel('t / s'); ylabel('s(iT)');

figure;

freqz(s, 1);

subplot(2,1,1); ylim([-50 50]); title('Spektrum von s');

% Normierte Frequenz in freqz (1 = fa/2): f/(fa/2)

% F1 = 15 Hz -> 15/150 = 0.1, F2 = 30 Hz -> 30/150 = 0.2

% Breite Spitzen / Leckeffekt, weil nur 0.3 s (4.5 Perioden von F1) vorhanden

%% 3(b) FIR-Kerbfilter 2. Ordnung für F1

% Nullstellen auf dem Einheitskreis bei e^{±jΩ1}, Ω1 = 2π·15/300 = π/10

% H(z) = (1 - e^{jΩ1}z^-1)(1 - e^{-jΩ1}z^-1) = 1 - 2cos(Ω1)·z^-1 + z^-2

fa = 300; F1 = 15;

W1 = 2*pi*F1/fa;

h = [1 -2*cos(W1) 1];

disp('Kerbfilter h:'); disp(h);

%% 3(c) Impulsantwort und Übertragungsfunktion

% Kerbfilter aus 3(b) (damit der Abschnitt einzeln läuft)

fa = 300; F1 = 15;

W1 = 2*pi*F1/fa;

h = [1 -2*cos(W1) 1];

figure;

stem(0:2, h, 'filled'); grid on

title('Impulsantwort Kerbfilter'); xlabel('i'); ylabel('h[i]');

figure; zplane(h, 1); title('PN-Diagramm Kerbfilter');

figure; freqz(h, 1); title('Frequenz-/Phasengang Kerbfilter');

% H(Ω) = e^{-jΩ}·(2cosΩ - 2cos(Ω1)) -> Nullstelle bei 0.1, aber keine Verstärkung 1 sonst

%% 3(d) Filtern und mit s2 vergleichen

% Signal aus 3(a) und Kerbfilter aus 3(b) (damit der Abschnitt einzeln läuft)

fa = 300; T = 1/fa;

F1 = 15; F2 = 2*F1;

t = 0:T:0.3-T;

s2 = sin(2*pi*F2*t);

s = sin(2*pi*F1*t) + s2;

W1 = 2*pi*F1/fa;

h = [1 -2*cos(W1) 1];

y = filter(h, 1, s);

W2 = 2*pi*F2/fa;

H2 = 2*cos(W2) - 2*cos(W1); % reeller Anteil von H bei F2 (ohne e^{-jΩ})

fprintf('Verstärkung bei F2: %.4f\n', H2);

figure;

plot(t, y, '-x', t, s2, '--o'); grid on

title('Gefiltertes Signal y und s_2'); xlabel('t / s');

legend('y = h * s', 's_2');

% Unterschiede:

% 1. Amplitude: |H(F2)| = |2cos(π/5) - 2cos(π/10)| ≈ 0.284 -> y deutlich kleiner

% 2. Vorzeichen: H(F2) negativ -> Phasendrehung um π

% 3. Verzögerung: e^{-jΩ} -> 1 Abtastwert (3.3 ms), lineare Phase

% 4. Einschwingen: die ersten 2 Werte falsch, da Filterspeicher leer startet

figure;

plot(t(1:end-1), y(2:end)/H2, '-x', t(1:end-1), s2(1:end-1), '--o'); grid on

title('y / H(F2), um 1 Abtastwert verschoben, und s_2'); xlabel('t / s');

legend('y / H(F2)', 's_2');