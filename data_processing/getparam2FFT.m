function [gz_data, N, T, fs] = getparam2FFT(gz_data, time_data)

%% --- Vorverarbeitung der Beschleunigungsdaten ---
% Offset entfernen, um Signal um Null zu zentrieren (wichtig für FFT und Hüllkurve)
gz_data = gz_data - mean(gz_data);

% Anzahl der Samples, Samplingperiode und Frequenz bestimmen
N = length(gz_data);
T = mean(diff(time_data));
fs = 1 / T;
