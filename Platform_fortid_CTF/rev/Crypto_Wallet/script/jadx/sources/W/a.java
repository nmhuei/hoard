package W;

import androidx.lifecycle.J;
import p023o.k;

/* JADX INFO: loaded from: classes.dex */
public class a extends J {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final k f611c = new k();

    @Override // androidx.lifecycle.J
    public final void a() {
        k kVar = this.f611c;
        int i2 = kVar.f2920c;
        if (i2 > 0) {
            kVar.b[0].getClass();
            throw new ClassCastException();
        }
        Object[] objArr = kVar.b;
        for (int i3 = 0; i3 < i2; i3++) {
            objArr[i3] = null;
        }
        kVar.f2920c = 0;
    }
}
