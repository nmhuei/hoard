package X;

import android.content.ComponentName;
import android.content.Context;
import android.os.Build;
import java.lang.ref.WeakReference;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.ThreadPoolExecutor;
import java.util.concurrent.TimeUnit;
import p006e.AbstractC0106j;
import p006e.z;

/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class h implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f632a;
    public final /* synthetic */ Context b;

    public /* synthetic */ h(Context context, int i2) {
        this.f632a = i2;
        this.b = context;
    }

    /* JADX WARN: Code duplicated, block: B:24:0x0063  */
    @Override // java.lang.Runnable
    public final void run() throws Throwable {
        G.f fVar;
        Object systemService;
        Context context;
        switch (this.f632a) {
            case 0:
                new ThreadPoolExecutor(0, 1, 0L, TimeUnit.MILLISECONDS, new LinkedBlockingQueue()).execute(new h(this.b, 1));
                break;
            case 1:
                g.s(this.b, new e(), g.f625a, false);
                break;
            default:
                int i2 = Build.VERSION.SDK_INT;
                if (i2 >= 33) {
                    Context context2 = this.b;
                    ComponentName componentName = new ComponentName(context2, "androidx.appcompat.app.AppLocalesMetadataHolderService");
                    if (context2.getPackageManager().getComponentEnabledSetting(componentName) != 1) {
                        if (i2 >= 33) {
                            p023o.g gVar = p006e.n.g;
                            gVar.getClass();
                            p023o.b bVar = new p023o.b(gVar);
                            while (true) {
                                if (bVar.hasNext()) {
                                    p006e.n nVar = (p006e.n) ((WeakReference) bVar.next()).get();
                                    if (nVar != null && (context = ((z) nVar).f2227k) != null) {
                                        systemService = context.getSystemService("locale");
                                    }
                                } else {
                                    systemService = null;
                                }
                            }
                            if (systemService != null) {
                                fVar = new G.f(new G.g(p006e.k.a(systemService)));
                            } else {
                                fVar = G.f.b;
                            }
                        } else {
                            fVar = p006e.n.f2162c;
                            if (fVar == null) {
                                fVar = G.f.b;
                            }
                        }
                        if (fVar.f173a.f174a.isEmpty()) {
                            String strE = p043z.c.e(context2);
                            Object systemService2 = context2.getSystemService("locale");
                            if (systemService2 != null) {
                                p006e.k.b(systemService2, AbstractC0106j.a(strE));
                            }
                        }
                        context2.getPackageManager().setComponentEnabledSetting(componentName, 1, 1);
                    }
                }
                p006e.n.f = true;
                break;
        }
    }
}
