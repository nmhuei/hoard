package p011i;

import H.k;
import android.content.Context;
import android.content.ContextWrapper;
import android.view.LayoutInflater;
import android.view.View;
import android.view.WindowManager;
import android.widget.AdapterView;
import androidx.appcompat.view.menu.ExpandedMenuView;
import p006e.C0098b;
import p006e.DialogInterfaceC0102f;

/* JADX INFO: loaded from: classes.dex */
public final class i implements y, AdapterView.OnItemClickListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public Context f2500a;
    public LayoutInflater b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public m f2501c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public ExpandedMenuView f2502d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public x f2503e;
    public h f;

    public i(ContextWrapper contextWrapper) {
        this.f2500a = contextWrapper;
        this.b = LayoutInflater.from(contextWrapper);
    }

    @Override // p011i.y
    public final void a(m mVar, boolean z2) {
        x xVar = this.f2503e;
        if (xVar != null) {
            xVar.a(mVar, z2);
        }
    }

    @Override // p011i.y
    public final void c() {
        h hVar = this.f;
        if (hVar != null) {
            hVar.notifyDataSetChanged();
        }
    }

    @Override // p011i.y
    public final boolean d(o oVar) {
        return false;
    }

    @Override // p011i.y
    public final boolean f() {
        return false;
    }

    @Override // p011i.y
    public final void g(Context context, m mVar) {
        if (this.f2500a != null) {
            this.f2500a = context;
            if (this.b == null) {
                this.b = LayoutInflater.from(context);
            }
        }
        this.f2501c = mVar;
        h hVar = this.f;
        if (hVar != null) {
            hVar.notifyDataSetChanged();
        }
    }

    @Override // p011i.y
    public final void i(x xVar) {
        throw null;
    }

    @Override // p011i.y
    public final boolean j(o oVar) {
        return false;
    }

    @Override // p011i.y
    public final boolean k(E e2) {
        if (!e2.hasVisibleItems()) {
            return false;
        }
        n nVar = new n();
        nVar.f2530a = e2;
        Context context = e2.f2509a;
        k kVar = new k(context);
        C0098b c0098b = (C0098b) kVar.b;
        i iVar = new i(c0098b.f2121a);
        nVar.f2531c = iVar;
        iVar.f2503e = nVar;
        e2.b(iVar, context);
        i iVar2 = nVar.f2531c;
        if (iVar2.f == null) {
            iVar2.f = new h(iVar2);
        }
        c0098b.g = iVar2.f;
        c0098b.f2125h = nVar;
        View view = e2.f2520o;
        if (view != null) {
            c0098b.f2124e = view;
        } else {
            c0098b.f2122c = e2.f2519n;
            c0098b.f2123d = e2.f2518m;
        }
        c0098b.f = nVar;
        DialogInterfaceC0102f dialogInterfaceC0102fA = kVar.a();
        nVar.b = dialogInterfaceC0102fA;
        dialogInterfaceC0102fA.setOnDismissListener(nVar);
        WindowManager.LayoutParams attributes = nVar.b.getWindow().getAttributes();
        attributes.type = 1003;
        attributes.flags |= 131072;
        nVar.b.show();
        x xVar = this.f2503e;
        if (xVar == null) {
            return true;
        }
        xVar.l(e2);
        return true;
    }

    @Override // android.widget.AdapterView.OnItemClickListener
    public final void onItemClick(AdapterView adapterView, View view, int i2, long j2) {
        this.f2501c.q(this.f.getItem(i2), this, 0);
    }
}
