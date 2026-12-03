package dev.boduarelabs.spowny

import android.media.MediaRecorder
import android.os.Build
import android.service.notification.NotificationListenerService
import android.service.notification.StatusBarNotification
import java.io.File

/** Parte da sola quando Spotify suona: legge titolo/artista dalla notifica
    multimediale e registra dal microfono. Si ferma al cambio brano o
    quando la notifica sparisce (pausa lunga/chiusura). */
class SpotifyWatchService : NotificationListenerService() {

    private var rec: MediaRecorder? = null
    private var currentTitle: String? = null

    override fun onNotificationPosted(sbn: StatusBarNotification) {
        if (sbn.packageName != "com.spotify.music") return
        val ex = sbn.notification.extras ?: return
        val title = ex.getString("android.title")?.trim().orEmpty()
        if (title.isBlank() || title == currentTitle) return
        stopRec()
        val artist = ex.getString("android.text")?.trim().orEmpty()
        val base = (if (artist.isNotBlank() && artist != title) "$artist - $title" else title)
            .replace(Regex("[<>:\"/\\\\|?*]"), "_").take(100)
        try {
            val f = File(getExternalFilesDir(null), "spotify-$base.m4a")
            rec = (if (Build.VERSION.SDK_INT >= 31) MediaRecorder(this) else MediaRecorder()).apply {
                setAudioSource(MediaRecorder.AudioSource.MIC)
                setOutputFormat(MediaRecorder.OutputFormat.MPEG_4)
                setAudioEncoder(MediaRecorder.AudioEncoder.AAC)
                setOutputFile(f.absolutePath)
                prepare(); start()
            }
            currentTitle = title
        } catch (_: Exception) {
            rec = null
            currentTitle = null
        }
    }

    override fun onNotificationRemoved(sbn: StatusBarNotification) {
        if (sbn.packageName == "com.spotify.music") stopRec()
    }

    private fun stopRec() {
        try {
            rec?.apply { stop(); release() }
        } catch (_: Exception) {
        }
        rec = null
        currentTitle = null
    }
}
