package androidx.activity;

import android.window.OnBackInvokedCallback;
import p006e.z;

/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class o implements OnBackInvokedCallback {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f962a;
    public final /* synthetic */ Object b;

    public /* synthetic */ o(int i2, Object obj) {
        this.f962a = i2;
        this.b = obj;
    }

    public final void onBackInvoked() {
        switch (this.f962a) {
            case 0:
                S0.a aVar = (S0.a) this.b;
                T0.c.e(aVar, "$onBackInvoked");
                aVar.a();
                break;
            case 1:
                ((z) this.b).C();
                break;
            default:
                ((Runnable) this.b).run();
                break;
        }
    }
}
