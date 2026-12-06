package androidx.emoji2.text;

import android.os.Trace;

/* JADX INFO: loaded from: classes.dex */
public final class l implements Runnable {
    @Override // java.lang.Runnable
    public final void run() {
        try {
            int i2 = G.h.f175a;
            Trace.beginSection("EmojiCompat.EmojiCompatInitializer.run");
            if (i.f1198k != null) {
                i.a().c();
            }
        } finally {
            int i3 = G.h.f175a;
            Trace.endSection();
        }
    }
}
