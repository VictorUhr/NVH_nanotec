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