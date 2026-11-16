package androidx.lifecycle;

import android.app.Application;
import android.content.Context;
import android.os.Handler;
import java.util.List;

/* JADX INFO: loaded from: classes.dex */
public final class ProcessLifecycleInitializer implements p001b0.b {
    @Override // p001b0.b
    public final List a() {
        return M0.l.g;
    }

    @Override // p001b0.b
    public final Object b(Context context) {
        T0.c.e(context, "context");
        p001b0.a aVarC = p001b0.a.c(context);
        T0.c.d(aVarC, "getInstance(context)");
        if (!aVarC.b.contains(ProcessLifecycleInitializer.class)) {
            throw new IllegalStateException("ProcessLifecycleInitializer cannot be initialized lazily.\n               Please ensure that you have:\n               <meta-data\n                   android:name='androidx.lifecycle.ProcessLifecycleInitializer'\n                   android:value='androidx.startup' />\n               under InitializationProvider in your AndroidManifest.xml");
        }
        if (!o.f1475a.getAndSet(true)) {
            Context applicationContext = context.getApplicationContext();
            T0.c.c(applicationContext, "null cannot be cast to non-null type android.app.Application");
            ((Application) applicationContext).registerActivityLifecycleCallbacks(new n());
        }
        B b = B.f1443i;
        b.getClass();
        b.f1447e = new Handler();
        b.f.d(EnumC0088l.ON_CREATE);
        Context applicationContext2 = context.getApplicationContext();
        T0.c.c(applicationContext2, "null cannot be cast to non-null type android.app.Application");
        ((Application) applicationContext2).registerActivityLifecycleCallbacks(new A(b));
        return b;
    }
}
