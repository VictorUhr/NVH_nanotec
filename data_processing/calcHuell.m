function [envelope] = calcHuell(gz_data)

analytic_signal = hilbert(gz_data);     % Hilbert-Transformation erzeugt komplexes Signal
envelope = abs(analytic_signal);        % Betrag = Hüllkurve