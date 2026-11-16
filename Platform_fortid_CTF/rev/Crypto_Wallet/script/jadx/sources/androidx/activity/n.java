package androidx.activity;

import androidx.fragment.app.y;
import java.util.ListIterator;

/* JADX INFO: loaded from: classes.dex */
public final class n extends T0.d implements S0.a {
    public final /* synthetic */ int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ u f961h;

    public /* synthetic */ n(u uVar, int i2) {
        this.g = i2;
        this.f961h = uVar;
    }

    @Override // S0.a
    public final Object a() {
        Object objPrevious;
        switch (this.g) {
            case 0:
                this.f961h.b();
                break;
            case 1:
                u uVar = this.f961h;
                M0.a aVar = uVar.b;
                ListIterator listIterator = aVar.listIterator(aVar.size());
                while (listIterator.hasPrevious()) {
                    objPrevious = listIterator.previous();
                    if (((y) objPrevious).f1439a) {
                        uVar.f976c = null;
                        break;
                    }
                }
                objPrevious = null;
                uVar.f976c = null;
                break;
            default:
                this.f961h.b();
                break;
        }
        return L0.d.f498c;
    }
}
