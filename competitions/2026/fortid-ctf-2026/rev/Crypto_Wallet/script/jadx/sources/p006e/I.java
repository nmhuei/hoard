package p006e;

import B.i;
import H0.n;
import android.content.Context;
import android.view.MenuInflater;
import android.view.MenuItem;
import android.view.View;
import androidx.appcompat.widget.ActionBarContextView;
import java.lang.ref.WeakReference;
import p009h.a;
import p009h.h;
import p011i.k;
import p011i.m;
import p013j.C0132k;

/* JADX INFO: loaded from: classes.dex */
public final class I extends a implements k {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Context f2093c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final m f2094d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public i f2095e;
    public WeakReference f;
    public final /* synthetic */ J g;

    public I(J j2, Context context, i iVar) {
        this.g = j2;
        this.f2093c = context;
        this.f2095e = iVar;
        m mVar = new m(context);
        mVar.f2517l = 1;
        this.f2094d = mVar;
        mVar.f2512e = this;
    }

    @Override // p009h.a
    public final void a() {
        J j2 = this.g;
        if (j2.f2108o != this) {
            return;
        }
        if (j2.f2115v) {
            j2.f2109p = this;
            j2.f2110q = this.f2095e;
        } else {
            this.f2095e.E(this);
        }
        this.f2095e = null;
        j2.Z(false);
        ActionBarContextView actionBarContextView = j2.f2105l;
        if (actionBarContextView.f1019k == null) {
            actionBarContextView.e();
        }
        j2.f2102i.setHideOnContentScrollEnabled(j2.f2097A);
        j2.f2108o = null;
    }

    @Override // p009h.a
    public final View b() {
        WeakReference weakReference = this.f;
        if (weakReference != null) {
            return (View) weakReference.get();
        }
        return null;
    }

    @Override // p009h.a
    public final m c() {
        return this.f2094d;
    }

    @Override // p009h.a
    public final MenuInflater d() {
        return new h(this.f2093c);
    }

    @Override // p009h.a
    public final CharSequence e() {
        return this.g.f2105l.getSubtitle();
    }

    @Override // p009h.a
    public final CharSequence f() {
        return this.g.f2105l.getTitle();
    }

    @Override // p011i.k
    public final void g(m mVar) {
        if (this.f2095e == null) {
            return;
        }
        h();
        C0132k c0132k = this.g.f2105l.f1014d;
        if (c0132k != null) {
            c0132k.l();
        }
    }

    @Override // p009h.a
    public final void h() {
        if (this.g.f2108o != this) {
            return;
        }
        m mVar = this.f2094d;
        mVar.w();
        try {
            this.f2095e.F(this, mVar);
        } finally {
            mVar.v();
        }
    }

    @Override // p009h.a
    public final boolean i() {
        return this.g.f2105l.f1027s;
    }

    @Override // p009h.a
    public final void j(View view) {
        this.g.f2105l.setCustomView(view);
        this.f = new WeakReference(view);
    }

    @Override // p009h.a
    public final void k(int i2) {
        l(this.g.g.getResources().getString(i2));
    }

    @Override // p009h.a
    public final void l(CharSequence charSequence) {
        this.g.f2105l.setSubtitle(charSequence);
    }

    @Override // p009h.a
    public final void m(int i2) {
        n(this.g.g.getResources().getString(i2));
    }

    @Override // p009h.a
    public final void n(CharSequence charSequence) {
        this.g.f2105l.setTitle(charSequence);
    }

    @Override // p011i.k
    public final boolean o(m mVar, MenuItem menuItem) {
        i iVar = this.f2095e;
        if (iVar != null) {
            return ((n) iVar.b).n(this, menuItem);
        }
        return false;
    }

    @Override // p009h.a
    public final void p(boolean z2) {
        this.b = z2;
        this.g.f2105l.setTitleOptional(z2);
    }
}
