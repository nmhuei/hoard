package p009h;

import B.i;
import H0.n;
import android.content.Context;
import android.view.MenuInflater;
import android.view.MenuItem;
import android.view.View;
import androidx.appcompat.widget.ActionBarContextView;
import java.lang.ref.WeakReference;
import p011i.k;
import p011i.m;
import p013j.C0132k;

/* JADX INFO: loaded from: classes.dex */
public final class d extends a implements k {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public Context f2383c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public ActionBarContextView f2384d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public i f2385e;
    public WeakReference f;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public m f2386h;

    @Override // p009h.a
    public final void a() {
        if (this.g) {
            return;
        }
        this.g = true;
        this.f2385e.E(this);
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
        return this.f2386h;
    }

    @Override // p009h.a
    public final MenuInflater d() {
        return new h(this.f2384d.getContext());
    }

    @Override // p009h.a
    public final CharSequence e() {
        return this.f2384d.getSubtitle();
    }

    @Override // p009h.a
    public final CharSequence f() {
        return this.f2384d.getTitle();
    }

    @Override // p011i.k
    public final void g(m mVar) {
        h();
        C0132k c0132k = this.f2384d.f1014d;
        if (c0132k != null) {
            c0132k.l();
        }
    }

    @Override // p009h.a
    public final void h() {
        this.f2385e.F(this, this.f2386h);
    }

    @Override // p009h.a
    public final boolean i() {
        return this.f2384d.f1027s;
    }

    @Override // p009h.a
    public final void j(View view) {
        this.f2384d.setCustomView(view);
        this.f = view != null ? new WeakReference(view) : null;
    }

    @Override // p009h.a
    public final void k(int i2) {
        l(this.f2383c.getString(i2));
    }

    @Override // p009h.a
    public final void l(CharSequence charSequence) {
        this.f2384d.setSubtitle(charSequence);
    }

    @Override // p009h.a
    public final void m(int i2) {
        n(this.f2383c.getString(i2));
    }

    @Override // p009h.a
    public final void n(CharSequence charSequence) {
        this.f2384d.setTitle(charSequence);
    }

    @Override // p011i.k
    public final boolean o(m mVar, MenuItem menuItem) {
        return ((n) this.f2385e.b).n(this, menuItem);
    }

    @Override // p009h.a
    public final void p(boolean z2) {
        this.b = z2;
        this.f2384d.setTitleOptional(z2);
    }
}
