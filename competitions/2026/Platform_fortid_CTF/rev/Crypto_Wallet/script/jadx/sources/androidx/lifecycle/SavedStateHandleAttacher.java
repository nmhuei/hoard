package androidx.lifecycle;

import android.os.Bundle;

/* JADX INFO: loaded from: classes.dex */
public final class SavedStateHandleAttacher implements p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final H f1462a;

    public SavedStateHandleAttacher(H h2) {
        this.f1462a = h2;
    }

    @Override // androidx.lifecycle.p
    public final void b(r rVar, EnumC0088l enumC0088l) {
        if (enumC0088l != EnumC0088l.ON_CREATE) {
            throw new IllegalStateException(("Next event must be ON_CREATE, it was " + enumC0088l).toString());
        }
        rVar.d().f(this);
        H h2 = this.f1462a;
        if (h2.b) {
            return;
        }
        Bundle bundleC = h2.f1454a.c("androidx.lifecycle.internal.SavedStateHandlesProvider");
        Bundle bundle = new Bundle();
        Bundle bundle2 = h2.f1455c;
        if (bundle2 != null) {
            bundle.putAll(bundle2);
        }
        if (bundleC != null) {
            bundle.putAll(bundleC);
        }
        h2.f1455c = bundle;
        h2.b = true;
    }
}
