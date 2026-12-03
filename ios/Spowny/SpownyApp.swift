import SwiftUI
import AVFoundation

/// Shell fedele: classifica link, gestisce la coda, registra mentre suona.
@main
struct SpownyApp: App {
    var body: some Scene {
        WindowGroup { ContentView() }
    }
}

struct Job: Identifiable {
    let id = UUID()
    let label: String
    let via: String
}

struct ContentView: View {
    @State private var text = ""
    @State private var jobs: [Job] = []
    @State private var status = "La coda vive solo su questo iPhone. Il download MP3 avviene sul PC (stessa coda)."
    @State private var recorder: AVAudioRecorder?
    @State private var recording = false

    var body: some View {
        ZStack {
            Color(red: 11 / 255, green: 11 / 255, blue: 13 / 255).ignoresSafeArea()
            VStack(alignment: .leading, spacing: 12) {
                Text("SPOWNY  •  spooni")
                    .foregroundColor(Color(red: 232 / 255, green: 179 / 255, blue: 75 / 255))
                    .font(.headline)
                TextField("Incolla link Spotify/YouTube o un titolo…", text: $text)
                    .textFieldStyle(.roundedBorder)
                Button("+ Aggiungi alla coda") {
                    let (via, _) = classify(text)
                    guard via != "?" else {
                        status = "Non ho capito: incolla un link Spotify/YouTube o un titolo."
                        return
                    }
                    jobs.append(Job(label: text.trimmingCharacters(in: .whitespaces), via: via))
                    status = "\(jobs.count) in coda. Sul PC: spowny get."
                    text = ""
                }
                .buttonStyle(.borderedProminent)
                Button(recording ? "■ Ferma e salva" : "● Registra mentre suona") {
                    toggleRec()
                }
                .buttonStyle(.bordered)
                Text(status).foregroundColor(.gray).font(.caption)
                List(jobs) { j in
                    Text("• [\(j.via)] \(j.label)").foregroundColor(.white)
                        .listRowBackground(Color(red: 11 / 255, green: 11 / 255, blue: 13 / 255))
                }
                .listStyle(.plain)
                Spacer()
            }
            .padding()
        }
    }

    /// Registratore: cattura cio' che suona, non un download (solo microfono).
    private func toggleRec() {
        if recording {
            recorder?.stop()
            recorder = nil
            recording = false
            status = "Salvato nei Documenti dell'app."
            return
        }
        let session = AVAudioSession.sharedInstance()
        do {
            try session.setCategory(.playAndRecord, mode: .default)
            try session.setActive(true)
            let dir = FileManager.default.urls(for: .documentDirectory, in: .userDomainMask)[0]
            let fmt = DateFormatter()
            fmt.dateFormat = "yyyyMMdd-HHmmss"
            let url = dir.appendingPathComponent("spowny-rec-\(fmt.string(from: Date())).m4a")
            recorder = try AVAudioRecorder(url: url, settings: [
                AVFormatIDKey: Int(kAudioFormatMPEG4AAC),
                AVSampleRateKey: 44100,
                AVNumberOfChannelsKey: 1,
            ])
            recorder?.record()
            recording = true
            jobs.append(Job(label: url.lastPathComponent, via: "rec"))
            status = "Registrazione… fai partire il brano."
        } catch {
            status = "Registrazione KO: \(error.localizedDescription)"
        }
    }

    /// Stessa regola del PC (urls.py): solo classificazione, niente rete.
    private func classify(_ raw: String) -> (String, String) {
        let s = raw.trimmingCharacters(in: .whitespaces)
        if s.contains("open.spotify.com") {
            let tail = s.components(separatedBy: "open.spotify.com/").last?
                .components(separatedBy: "?").first?.trimmingCharacters(in: .init(charactersIn: "/")) ?? ""
            let p = tail.components(separatedBy: "/")
            if p.count >= 2 && ["track", "playlist", "album"].contains(p[0]) {
                return (p[0] == "track" ? "spotify" : "playlist", s)
            }
            return ("?", s)
        }
        if s.contains("youtu.be/") {
            let id = s.components(separatedBy: "youtu.be/").last?
                .components(separatedBy: "?").first?
                .components(separatedBy: "&").first?.trimmingCharacters(in: .init(charactersIn: "/")) ?? ""
            return id.isEmpty ? ("?", s) : ("youtube", s)
        }
        if s.contains("youtube.com") || s.contains("music.youtube.com") {
            if s.contains("list=") { return ("playlist", s) }
            if s.contains("watch") && s.contains("v=") { return ("youtube", s) }
            return ("?", s)
        }
        return s.isEmpty ? ("?", s) : ("search", s)
    }
}
