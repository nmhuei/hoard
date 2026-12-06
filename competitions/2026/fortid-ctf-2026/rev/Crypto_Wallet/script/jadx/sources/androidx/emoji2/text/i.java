package androidx.emoji2.text;

import K.C0018j;
import android.os.Handler;
import android.os.Looper;
import android.text.Spannable;
import android.text.SpannableString;
import android.text.Spanned;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.concurrent.locks.ReentrantReadWriteLock;

/* JADX INFO: loaded from: classes.dex */
public final class i {

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public static final Object f1197j = new Object();

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public static volatile i f1198k;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ReentrantReadWriteLock f1199a;
    public final p023o.g b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public volatile int f1200c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final Handler f1201d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final f f1202e;
    public final h f;
    public final F0.e g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final int f1203h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final d f1204i;

    public i(q qVar) {
        ReentrantReadWriteLock reentrantReadWriteLock = new ReentrantReadWriteLock();
        this.f1199a = reentrantReadWriteLock;
        this.f1200c = 3;
        h hVar = (h) qVar.b;
        this.f = hVar;
        int i2 = qVar.f873a;
        this.f1203h = i2;
        this.f1204i = (d) qVar.f874c;
        this.f1201d = new Handler(Looper.getMainLooper());
        this.b = new p023o.g();
        this.g = new F0.e(16);
        f fVar = new f(this);
        this.f1202e = fVar;
        reentrantReadWriteLock.writeLock().lock();
        if (i2 == 0) {
            try {
                this.f1200c = 0;
            } catch (Throwable th) {
                this.f1199a.writeLock().unlock();
                throw th;
            }
        }
        reentrantReadWriteLock.writeLock().unlock();
        if (b() == 0) {
            try {
                hVar.t(new e(fVar));
            } catch (Throwable th2) {
                d(th2);
            }
        }
    }

    public static i a() {
        i iVar;
        synchronized (f1197j) {
            try {
                iVar = f1198k;
                if (!(iVar != null)) {
                    throw new IllegalStateException("EmojiCompat is not initialized.\n\nYou must initialize EmojiCompat prior to referencing the EmojiCompat instance.\n\nThe most likely cause of this error is disabling the EmojiCompatInitializer\neither explicitly in AndroidManifest.xml, or by including\nandroidx.emoji2:emoji2-bundled.\n\nAutomatic initialization is typically performed by EmojiCompatInitializer. If\nyou are not expecting to initialize EmojiCompat manually in your application,\nplease check to ensure it has not been removed from your APK's manifest. You can\ndo this in Android Studio using Build > Analyze APK.\n\nIn the APK Analyzer, ensure that the startup entry for\nEmojiCompatInitializer and InitializationProvider is present in\n AndroidManifest.xml. If it is missing or contains tools:node=\"remove\", and you\nintend to use automatic configuration, verify:\n\n  1. Your application does not include emoji2-bundled\n  2. All modules do not contain an exclusion manifest rule for\n     EmojiCompatInitializer or InitializationProvider. For more information\n     about manifest exclusions see the documentation for the androidx startup\n     library.\n\nIf you intend to use emoji2-bundled, please call EmojiCompat.init. You can\nlearn more in the documentation for BundledEmojiCompatConfig.\n\nIf you intended to perform manual configuration, it is recommended that you call\nEmojiCompat.init immediately on application startup.\n\nIf you still cannot resolve this issue, please open a bug with your specific\nconfiguration to help improve error message.");
                }
            } catch (Throwable th) {
                throw th;
            }
        }
        return iVar;
    }

    public final int b() {
        this.f1199a.readLock().lock();
        try {
            return this.f1200c;
        } finally {
            this.f1199a.readLock().unlock();
        }
    }

    public final void c() {
        if (!(this.f1203h == 1)) {
            throw new IllegalStateException("Set metadataLoadStrategy to LOAD_STRATEGY_MANUAL to execute manual loading");
        }
        if (b() == 1) {
            return;
        }
        this.f1199a.writeLock().lock();
        try {
            if (this.f1200c == 0) {
                this.f1199a.writeLock().unlock();
                return;
            }
            this.f1200c = 0;
            this.f1199a.writeLock().unlock();
            f fVar = this.f1202e;
            i iVar = fVar.f1195a;
            try {
                iVar.f.t(new e(fVar));
            } catch (Throwable th) {
                iVar.d(th);
            }
        } catch (Throwable th2) {
            this.f1199a.writeLock().unlock();
            throw th2;
        }
    }

    public final void d(Throwable th) {
        ArrayList arrayList = new ArrayList();
        this.f1199a.writeLock().lock();
        try {
            this.f1200c = 2;
            arrayList.addAll(this.b);
            this.b.clear();
            this.f1199a.writeLock().unlock();
            this.f1201d.post(new H.b(arrayList, this.f1200c, th));
        } catch (Throwable th2) {
            this.f1199a.writeLock().unlock();
            throw th2;
        }
    }

    public final CharSequence e(CharSequence charSequence, int i2, int i3) {
        v[] vVarArr;
        if (!(b() == 1)) {
            throw new IllegalStateException("Not initialized yet");
        }
        if (i2 < 0) {
            throw new IllegalArgumentException("start cannot be negative");
        }
        if (i3 < 0) {
            throw new IllegalArgumentException("end cannot be negative");
        }
        A.a.i(i2 <= i3, "start should be <= than end");
        x xVar = null;
        if (charSequence == null) {
            return null;
        }
        A.a.i(i2 <= charSequence.length(), "start should be < than charSequence length");
        A.a.i(i3 <= charSequence.length(), "end should be < than charSequence length");
        if (charSequence.length() == 0 || i2 == i3) {
            return charSequence;
        }
        C0018j c0018j = this.f1202e.b;
        c0018j.getClass();
        boolean z2 = charSequence instanceof t;
        if (z2) {
            ((t) charSequence).a();
        }
        if (z2) {
            xVar = new x((Spannable) charSequence);
        } else {
            try {
                if (charSequence instanceof Spannable) {
                    xVar = new x((Spannable) charSequence);
                } else if ((charSequence instanceof Spanned) && ((Spanned) charSequence).nextSpanTransition(i2 - 1, i3 + 1, v.class) <= i3) {
                    xVar = new x();
                    xVar.f1228a = false;
                    xVar.b = new SpannableString(charSequence);
                }
            } finally {
                if (z2) {
                    ((t) charSequence).b();
                }
            }
        }
        if (xVar != null && (vVarArr = (v[]) xVar.b.getSpans(i2, i3, v.class)) != null && vVarArr.length > 0) {
            for (v vVar : vVarArr) {
                int spanStart = xVar.b.getSpanStart(vVar);
                int spanEnd = xVar.b.getSpanEnd(vVar);
                if (spanStart != i3) {
                    xVar.removeSpan(vVar);
                }
                i2 = Math.min(spanStart, i2);
                i3 = Math.max(spanEnd, i3);
            }
        }
        int i4 = i2;
        int i5 = i3;
        if (i4 != i5 && i4 < charSequence.length()) {
            x xVar2 = (x) c0018j.r(charSequence, i4, i5, Integer.MAX_VALUE, false, new B.i(xVar, 10, (F0.e) c0018j.b));
            if (xVar2 != null) {
                return xVar2.b;
            }
            if (!z2) {
                return charSequence;
            }
        } else if (!z2) {
            return charSequence;
        }
        return charSequence;
    }

    public final void f(g gVar) {
        A.a.k(gVar, "initCallback cannot be null");
        this.f1199a.writeLock().lock();
        try {
            if (this.f1200c == 1 || this.f1200c == 2) {
                this.f1201d.post(new H.b(Arrays.asList(gVar), this.f1200c, (Throwable) null));
            } else {
                this.b.add(gVar);
            }
        } finally {
            this.f1199a.writeLock().unlock();
        }
    }
}
