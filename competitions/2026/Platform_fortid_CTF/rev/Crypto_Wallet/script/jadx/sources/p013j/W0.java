package p013j;

import android.view.MenuItem;
import androidx.appcompat.widget.Toolbar;
import androidx.fragment.app.z;
import java.util.Iterator;
import java.util.concurrent.CopyOnWriteArrayList;
import p011i.k;
import p011i.m;

/* JADX INFO: loaded from: classes.dex */
public final class W0 implements InterfaceC0138n, k {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ Toolbar f2676a;

    public /* synthetic */ W0(Toolbar toolbar) {
        this.f2676a = toolbar;
    }

    @Override // p011i.k
    public void g(m mVar) {
        Toolbar toolbar = this.f2676a;
        C0132k c0132k = toolbar.f1093a.f1061t;
        if (c0132k == null || !c0132k.h()) {
            Iterator it = ((CopyOnWriteArrayList) toolbar.f1082G.f460c).iterator();
            while (it.hasNext()) {
                ((z) it.next()).f1442a.s();
            }
        }
    }

    @Override // p011i.k
    public boolean o(m mVar, MenuItem menuItem) {
        this.f2676a.getClass();
        return false;
    }
}
