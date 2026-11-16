package androidx.emoji2.text;

import android.content.Context;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import androidx.lifecycle.InterfaceC0080d;
import androidx.lifecycle.ProcessLifecycleInitializer;
import java.util.Collections;
import java.util.HashSet;
import java.util.List;

/* JADX INFO: loaded from: classes.dex */
public class EmojiCompatInitializer implements p001b0.b {
    @Override // p001b0.b
    public final List a() {
        return Collections.singletonList(ProcessLifecycleInitializer.class);
    }

    @Override // p001b0.b
    public final Object b(Context context) {
        Object objB;
        q qVar = new q(new C.g(context));
        qVar.f873a = 1;
        if (i.f1198k == null) {
            synchronized (i.f1197j) {
                try {
                    if (i.f1198k == null) {
                        i.f1198k = new i(qVar);
                    }
                } catch (Throwable th) {
                    throw th;
                }
            }
        }
        p001b0.a aVarC = p001b0.a.c(context);
        aVarC.getClass();
        synchronized (p001b0.a.f1603e) {
            try {
                objB = aVarC.f1604a.get(ProcessLifecycleInitializer.class);
                if (objB == null) {
                    objB = aVarC.b(ProcessLifecycleInitializer.class, new HashSet());
                }
            } catch (Throwable th2) {
                throw th2;
            }
        }
        final androidx.lifecycle.t tVarD = ((androidx.lifecycle.r) objB).d();
        tVarD.a(new InterfaceC0080d() { // from class: androidx.emoji2.text.EmojiCompatInitializer.1
            @Override // androidx.lifecycle.InterfaceC0080d
            public final void a() {
                EmojiCompatInitializer.this.getClass();
                (Build.VERSION.SDK_INT >= 28 ? b.a(Looper.getMainLooper()) : new Handler(Looper.getMainLooper())).postDelayed(new l(), 500L);
                tVarD.f(this);
            }
        });
        return Boolean.TRUE;
    }
}
