package dev.boduarelabs.spowny

import android.Manifest
import android.content.pm.PackageManager
import android.media.MediaRecorder
import android.os.Build
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import java.io.File
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

/** Shell fedele: classifica link, gestisce la coda, download vero su PC. */
class MainActivity : AppCompatActivity() {

    data class Job(val label: String, val via: String, var done: Boolean = false)
    private val jobs = mutableListOf<Job>()
    private var rec: MediaRecorder? = null
    private var recFile: File? = null
    private var listBox: LinearLayout? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(0xFF0B0B0D.toInt())
            setPadding(36, 56, 36, 56)
        }
        val top = TextView(this).apply {
            text = "SPOWNY  •  spooni"
            setTextColor(0xFFE8B34B.toInt()); textSize = 15f
        }
        val input = EditText(this).apply {
            hint = "Incolla link Spotify/YouTube o un titolo…"
            setHintTextColor(0xFF71717C.toInt())
            setTextColor(0xFFFFFFFF.toInt()); textSize = 15f
        }
        val status = TextView(this).apply {
            text = "La coda vive solo su questo telefono. Il download MP3 avviene sul PC (stessa coda)."
            setTextColor(0xFF9A9AA2.toInt()); textSize = 12f
        }
        val list = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        listBox = list
        val recBtn = Button(this).apply { text = "● Registra mentre suona" }
        recBtn.setOnClickListener {
            if (rec == null) startRec(status, recBtn) else stopRec(status, recBtn, list)
        }
        val btn = Button(this).apply { text = "+ Aggiungi alla coda" }
        btn.setOnClickListener {
            val raw = input.text.toString()
            val (via, label) = classify(raw)
            if (via == "?") {
                status.text = "Non ho capito: incolla un link Spotify/YouTube o un titolo."
                return@setOnClickListener
            }
            jobs.add(Job(label, via))
            status.text = "${jobs.size} in coda. Sul PC: spowny get."
            render(list)
            input.text.clear()
        }
        root.addView(top); root.addView(input); root.addView(btn)
        root.addView(recBtn); root.addView(status); root.addView(list)
        setContentView(root)
        ActivityCompat.requestPermissions(this, arrayOf(Manifest.permission.RECORD_AUDIO), 1)
    }

    override fun onResume() {
        super.onResume()
        // File registrati dal servizio automatico (Spotify) mentre eri via.
        val dir = getExternalFilesDir(null)
        val known = jobs.map { it.label }.toSet()
        var added = false
        dir?.listFiles { f -> f.extension == "m4a" }?.sortedBy { it.name }?.forEach { f ->
            if (f.name !in known) {
                jobs.add(Job(f.name, "auto"))
                added = true
            }
        }
        if (added) listBox?.let { render(it) }
    }

    /** Registratore: cattura cio' che suona, non un download. */
    private fun startRec(status: TextView, btn: Button) {
        if (ActivityCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) {
            status.text = "Serve il permesso microfono per registrare."
            return
        }
        try {
            val ts = SimpleDateFormat("yyyyMMdd-HHmmss", Locale.US).format(Date())
            recFile = File(getExternalFilesDir(null), "spowny-rec-$ts.m4a")
            rec = (if (Build.VERSION.SDK_INT >= 31) MediaRecorder(this) else MediaRecorder()).apply {
                setAudioSource(MediaRecorder.AudioSource.MIC)
                setOutputFormat(MediaRecorder.OutputFormat.MPEG_4)
                setAudioEncoder(MediaRecorder.AudioEncoder.AAC)
                setOutputFile(recFile!!.absolutePath)
                prepare(); start()
            }
            btn.text = "■ Ferma e salva"
            status.text = "Registrazione… fai partire il brano."
        } catch (e: Exception) {
            status.text = "Registrazione KO: ${e.message}"
            rec = null
        }
    }

    private fun stopRec(status: TextView, btn: Button, list: LinearLayout) {
        try {
            rec?.apply { stop(); release() }
            val f = recFile?.name ?: "registrazione.m4a"
            jobs.add(Job(f, "rec"))
            status.text = "Salvato: $f"
            render(list)
        } catch (e: Exception) {
            status.text = "Stop KO: ${e.message}"
        }
        rec = null
        btn.text = "● Registra mentre suona"
    }

    private fun render(list: LinearLayout) {
        list.removeAllViews()
        for (j in jobs) {
            list.addView(TextView(this).apply {
                text = "• [${j.via}] ${j.label}"
                setTextColor(0xFFFFFFFF.toInt()); textSize = 14f
                setPadding(0, 8, 0, 8)
            })
        }
    }

    /** Stessa regola del PC (urls.py): solo classificazione, niente rete. */
    internal fun classify(raw: String): Pair<String, String> {
        val s = raw.trim()
        if ("open.spotify.com" in s) {
            val tail = s.substringAfter("open.spotify.com/").substringBefore("?").trim('/')
            val p = tail.split("/")
            if (p.size >= 2 && p[0] in listOf("track", "playlist", "album"))
                return (if (p[0] == "track") "spotify" else "playlist") to s
            return "?" to s
        }
        if ("youtu.be/" in s) {
            val id = s.substringAfter("youtu.be/").substringBefore("?").substringBefore("&").trim('/')
            return if (id.isNotEmpty()) "youtube" to s else "?" to s
        }
        if ("youtube.com" in s || "music.youtube.com" in s) {
            if ("list=" in s) return "playlist" to s
            if ("watch" in s && "v=" in s) return "youtube" to s
            return "?" to s
        }
        return if (s.isEmpty()) "?" to s else "search" to s
    }
}
