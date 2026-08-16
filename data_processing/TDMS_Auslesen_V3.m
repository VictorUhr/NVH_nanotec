clc; clear; close all;

%% --- Datei auswählen und laden ---
[file, path] = uigetfile('*.tdms', 'Wähle eine TDMS-Datei'); 
if isequal(file, 0) 
    disp('Keine Datei ausgewählt.');
    return; 
end
file_path = fullfile(path, file);
[tdmsData, ~] = convertTDMS(0, file_path);

% Prüfen, ob Datenstruktur wie erwartet vorliegt (Schutz vor falschen Dateien)
if ~isfield(tdmsData, 'Data') || ~isfield(tdmsData.Data, 'MeasuredData')
    error('Fehler: TDMS-Datenstruktur ist unerwartet. Prüfe die Datei.');
end

%% --- Daten extrahieren ---
channels = tdmsData.Data.MeasuredData;

time_data = [];
gz_data = [];
force_data = [];
temp_data = struct();

% Über alle Kanäle iterieren, um Daten entsprechend dem Kanalnamen zuzuordnen
for i = 1:length(channels)
    % Kanalname in gültigen MATLAB-Variablennamen umwandeln
    channel_name = matlab.lang.makeValidName(channels(i).Name);
    data = channels(i).Data;
    if isempty(data)
        fprintf('Warning: Kanal %s enthält keine Daten und wird übersprungen.\n', channel_name);
        continue;
    end
    
    % Zuordnung je nach Kanalname (Große Flexibilität durch 'contains')
    if contains(channel_name, 'gZ', 'IgnoreCase', true)
        gz_data = data;          % Beschleunigung in Z-Richtung
    elseif contains(channel_name, 'Time', 'IgnoreCase', true)
        time_data = data;        % Zeitstempel
    elseif contains(channel_name, 'Force', 'IgnoreCase', true)
        force_data = data;       % Kraftsignal
    elseif contains(channel_name, 'Temp', 'IgnoreCase', true)
        temp_data.(channel_name) = data; % Temperaturkanäle dynamisch speichern
    end
end

% Sicherheitsabfrage: Ohne Zeit oder Beschleunigung ist Analyse sinnlos
if isempty(time_data) || isempty(gz_data)
    error('Fehler: Keine gültigen Zeit- oder Beschleunigungsdaten gefunden.');
end

%% --- Daten auf 20 Sekunden begrenzen ---
max_time = 20;

% Indizes der Messwerte, die innerhalb der ersten 20 Sekunden liegen
idx_20s = find(time_data <= max_time);

% Alle Signale auf die ersten 20 Sekunden zuschneiden, um Vergleichbarkeit zu gewährleisten
time_data = time_data(idx_20s);
if ~isempty(gz_data)
    gz_data = gz_data(idx_20s);
end
if ~isempty(force_data)
    force_data = force_data(idx_20s);
end

% Temperaturdaten ggf. kürzen oder bei unzureichender Länge entfernen
temp_names = fieldnames(temp_data);
for i = 1:length(temp_names)
    this_temp = temp_data.(temp_names{i});
    if length(this_temp) >= max(idx_20s)
        temp_data.(temp_names{i}) = this_temp(idx_20s);
    else
        fprintf('Warnung: Temperaturkanal %s ist kürzer als 20 Sekunden und wird nicht verwendet.\n', temp_names{i});
        temp_data = rmfield(temp_data, temp_names{i});
    end
end

%% --- Vorverarbeitung der Beschleunigungsdaten ---
% Offset entfernen, um Signal um Null zu zentrieren (wichtig für FFT und Hüllkurve)
gz_data = gz_data - mean(gz_data);

% Anzahl der Samples, Samplingperiode und Frequenz bestimmen
N = length(gz_data);
T = mean(diff(time_data));
fs = 1 / T;

%% --- FFT-Berechnung: Funktion für normierte Amplitude mit DC/Nyquist-Behandlung ---
function [freqs, amplitude_spectrum] = calcFFT(signal, fs, N)
    % FFT berechnen und auf Sample-Anzahl normieren (Amplitude pro Sample)
    FFT_full = fft(signal) / N;
    
    % Bestimmen, ob N gerade oder ungerade ist, um Nyquist-Frequenz zu berücksichtigen
    if mod(N,2) == 0
        pos_freq_end = N/2 + 1; % Nyquist-Frequenz liegt bei N/2+1 (inklusive)
    else
        pos_freq_end = (N + 1)/2; % Bei ungeradem N gibt es keine eindeutige Nyquist-Frequenz
    end
    
    % Nur positive Frequenzanteile verwenden (da FFT symmetrisch)
    FFT_pos = FFT_full(1:pos_freq_end);
    
    % DC (Index 1) und Nyquist (letzter Index bei geradem N) dürfen nicht verdoppelt werden,
    % alle anderen Frequenzen enthalten jedoch nur halbe Energie und werden daher verdoppelt.
    if pos_freq_end > 2
        FFT_pos(2:end-1) = FFT_pos(2:end-1) * 2;
    end
    
    % Betrag des komplexen FFT-Spektrums entspricht Amplitude
    amplitude_spectrum = abs(FFT_pos);
    
    % Frequenzachse von 0 bis Nyquist-Frequenz (fs/2)
    freqs = (0:pos_freq_end-1)*(fs/N);
end

%% --- Rohdatenplot ---
figure;
subplot(4,1,1);
plot(time_data, gz_data, 'b');
xlabel('Zeit / s'); ylabel('Beschleunigung / g');
title('Rohdaten'); grid on;

%% --- FFT der Beschleunigungsdaten ---
[freqs, gz_spectrum] = calcFFT(gz_data, fs, N);

% Hauptfrequenz suchen ab 5 Hz (Überrollfrequenzbereich)
min_freq = 5;
min_idx = find(freqs >= min_freq, 1);
[max_val, relative_peak_idx] = max(gz_spectrum(min_idx:end));
peak_idx = relative_peak_idx + min_idx - 1;
peak_freq = freqs(peak_idx);

subplot(4,1,2);
plot(freqs, gz_spectrum, 'r');
xlabel('Frequenz / Hz'); ylabel('Amplitude / g');
title('FFT der Beschleunigungsdaten'); grid on;
xlim([max(0, peak_freq - 600), min(freqs(end), peak_freq + 600)]);
ylim([0, max_val * 1.1]);

%% --- Hüllkurvenanalyse (Modulationserkennung) ---
analytic_signal = hilbert(gz_data);     % Hilbert-Transformation erzeugt komplexes Signal
envelope = abs(analytic_signal);        % Betrag = Hüllkurve

subplot(4,1,3);
plot(time_data, envelope, 'g', 'LineWidth', 2);
xlabel('Zeit / s'); ylabel('Beschleunigung / g');
title('Hüllkurve der Beschleunigungsdaten'); grid on;

[~, env_spectrum] = calcFFT(envelope, fs, N);

subplot(4,1,4);
plot(freqs, env_spectrum, 'm');
xlabel('Frequenz / Hz'); ylabel('Amplitude / g');
title('Hüllkurvenspektrum'); grid on;

[min_freq, min_idx] = deal(5, find(freqs >= 5, 1));
[max_val, relative_peak_idx] = max(env_spectrum(min_idx:end));
peak_idx = relative_peak_idx + min_idx - 1;
peak_freq = freqs(peak_idx);
xlim([max(0, peak_freq - 400), min(freqs(end), peak_freq + 400)]);
ylim([0, max_val * 1.1]);

%% --- Kraftdatenplot (wenn vorhanden) ---
if ~isempty(force_data)
    [~, force_spectrum] = calcFFT(force_data, fs, N);

    min_idx = find(freqs >= 5, 1);
    [max_val, relative_peak_idx] = max(force_spectrum(min_idx:end));
    peak_idx = relative_peak_idx + min_idx - 1;
    peak_freq = freqs(peak_idx);

    figure;
    subplot(2,1,1);
    plot(time_data, force_data, 'k');
    xlabel('Zeit / s'); ylabel('Kraft / N');
    title('Kraft über Zeit'); grid on;

    subplot(2,1,2);
    plot(freqs, force_spectrum, 'b');
    xlabel('Frequenz / Hz'); ylabel('Amplitude / N');
    title('FFT der Kraft'); grid on;
    xlim([max(0, peak_freq - 150), min(freqs(end), peak_freq + 150)]);
    ylim([0, max_val * 1.1]);
end

%% --- Temperaturdatenplot (wenn vorhanden) ---
if ~isempty(temp_data)
    figure;
    temp_names = fieldnames(temp_data);
    hold on;
    for i = 1:length(temp_names)
        plot(time_data, temp_data.(temp_names{i}), 'DisplayName', temp_names{i});
    end
    hold off;
    xlabel('Zeit / s'); ylabel('Temperatur / °C');
    title('Temperaturverläufe'); grid on;
    legend;
end
