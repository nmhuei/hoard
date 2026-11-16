package androidx.emoji2.text;

import android.content.Context;
import android.content.pm.PackageManager;
import android.os.Handler;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Objects;
import java.util.concurrent.LinkedBlockingDeque;
import java.util.concurrent.ThreadPoolExecutor;
import java.util.concurrent.TimeUnit;

/* JADX INFO: loaded from: classes.dex */
public final class p implements h {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Context f1212a;
    public final H.f b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final F0.e f1213c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final Object f1214d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public Handler f1215e;
    public ThreadPoolExecutor f;
    public ThreadPoolExecutor g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public P.e f1216h;

    public p(Context context, H.f fVar) {
        F0.e eVar = q.f1217d;
        this.f1214d = new Object();
        A.a.k(context, "Context cannot be null");
        this.f1212a = context.getApplicationContext();
        this.b = fVar;
        this.f1213c = eVar;
    }

    public final void a() {
        synchronized (this.f1214d) {
            try {
                this.f1216h = null;
                Handler handler = this.f1215e;
                if (handler != null) {
                    handler.removeCallbacks(null);
                }
                this.f1215e = null;
                ThreadPoolExecutor threadPoolExecutor = this.g;
                if (threadPoolExecutor != null) {
                    threadPoolExecutor.shutdown();
                }
                this.f = null;
                this.g = null;
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public final H.l b() {
        try {
            F0.e eVar = this.f1213c;
            Context context = this.f1212a;
            H.f fVar = this.b;
            eVar.getClass();
            Object[] objArr = {fVar};
            ArrayList arrayList = new ArrayList(1);
            Object obj = objArr[0];
            Objects.requireNonNull(obj);
            arrayList.add(obj);
            H.k kVarA = H.e.a(context, Collections.unmodifiableList(arrayList));
            int i2 = kVarA.f206a;
            if (i2 != 0) {
                throw new RuntimeException("fetchFonts failed (" + i2 + ")");
            }
            H.l[] lVarArr = (H.l[]) ((List) kVarA.b).get(0);
            if (lVarArr == null || lVarArr.length == 0) {
                throw new RuntimeException("fetchFonts failed (empty result)");
            }
            return lVarArr[0];
        } catch (PackageManager.NameNotFoundException e2) {
            throw new RuntimeException("provider not found", e2);
        }
    }

    @Override // androidx.emoji2.text.h
    public final void t(P.e eVar) {
        synchronized (this.f1214d) {
            this.f1216h = eVar;
        }
        synchronized (this.f1214d) {
            try {
                if (this.f1216h == null) {
                    return;
                }
                if (this.f == null) {
                    ThreadPoolExecutor threadPoolExecutor = new ThreadPoolExecutor(0, 1, 15L, TimeUnit.SECONDS, new LinkedBlockingDeque(), new a("emojiCompat"));
                    threadPoolExecutor.allowCoreThreadTimeOut(true);
                    this.g = threadPoolExecutor;
                    this.f = threadPoolExecutor;
                }
                this.f.execute(new G0.f(7, this));
            } catch (Throwable th) {
                throw th;
            }
        }
    }
}
