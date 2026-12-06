package p006e;

import G.f;
import android.content.ComponentName;
import android.content.Context;
import android.content.pm.PackageManager;
import android.os.Bundle;
import android.util.Log;
import android.view.View;
import android.view.ViewGroup;
import java.lang.ref.WeakReference;
import p023o.b;
import p023o.g;

/* JADX INFO: loaded from: classes.dex */
public abstract class n {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final l f2161a = new l(new m());
    public static final int b = -100;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static f f2162c = null;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static f f2163d = null;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static Boolean f2164e = null;
    public static boolean f = false;
    public static final g g = new g();

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static final Object f2165h = new Object();

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public static final Object f2166i = new Object();

    public static boolean b(Context context) {
        if (f2164e == null) {
            try {
                int i2 = E.f2087a;
                Bundle bundle = context.getPackageManager().getServiceInfo(new ComponentName(context, (Class<?>) E.class), D.a() | 128).metaData;
                if (bundle != null) {
                    f2164e = Boolean.valueOf(bundle.getBoolean("autoStoreLocales"));
                }
            } catch (PackageManager.NameNotFoundException unused) {
                Log.d("AppCompatDelegate", "Checking for metadata for AppLocalesMetadataHolderService : Service not found");
                f2164e = Boolean.FALSE;
            }
        }
        return f2164e.booleanValue();
    }

    public static void e(z zVar) {
        synchronized (f2165h) {
            try {
                g gVar = g;
                gVar.getClass();
                b bVar = new b(gVar);
                while (bVar.hasNext()) {
                    n nVar = (n) ((WeakReference) bVar.next()).get();
                    if (nVar == zVar || nVar == null) {
                        bVar.remove();
                    }
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    public abstract void a();

    public abstract void c();

    public abstract void d();

    public abstract boolean f(int i2);

    public abstract void h(int i2);

    public abstract void i(View view);

    public abstract void j(View view, ViewGroup.LayoutParams layoutParams);

    public abstract void k(CharSequence charSequence);
}
