package androidx.activity;

import androidx.fragment.app.y;
import java.util.ListIterator;

/* JADX INFO: loaded from: classes.dex */
public final class m extends T0.d implements S0.l {
    public final /* synthetic */ int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ u f960h;

    public /* synthetic */ m(u uVar, int i2) {
        this.g = i2;
        this.f960h = uVar;
    }

    @Override // S0.l
    public final Object b(Object obj) {
        Object objPrevious;
        Object objPrevious2;
        switch (this.g) {
            case 0:
                T0.c.e((b) obj, "backEvent");
                u uVar = this.f960h;
                M0.a aVar = uVar.b;
                ListIterator listIterator = aVar.listIterator(aVar.size());
                while (listIterator.hasPrevious()) {
                    objPrevious = listIterator.previous();
                    if (((y) objPrevious).f1439a) {
                        uVar.f976c = (y) objPrevious;
                        break;
                    }
                }
                objPrevious = null;
                uVar.f976c = (y) objPrevious;
                break;
            default:
                T0.c.e((b) obj, "backEvent");
                M0.a aVar2 = this.f960h.b;
                ListIterator listIterator2 = aVar2.listIterator(aVar2.size());
                while (listIterator2.hasPrevious()) {
                    objPrevious2 = listIterator2.previous();
                    if (((y) objPrevious2).f1439a) {
                        break;
                    }
                }
                objPrevious2 = null;
                break;
        }
        return L0.d.f498c;
    }
}
