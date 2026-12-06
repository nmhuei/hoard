package C0;

import android.graphics.Typeface;

/* JADX INFO: loaded from: classes.dex */
public final class a extends A.a {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final Typeface f62e;
    public final p025p.b f;
    public boolean g;

    public a(p025p.b bVar, Typeface typeface) {
        this.f62e = typeface;
        this.f = bVar;
    }

    @Override // A.a
    public final void f0(int i2) {
        if (this.g) {
            return;
        }
        p044z0.b bVar = (p044z0.b) this.f.f2923a;
        if (bVar.j(this.f62e)) {
            bVar.h(false);
        }
    }

    @Override // A.a
    public final void g0(Typeface typeface, boolean z2) {
        if (this.g) {
            return;
        }
        p044z0.b bVar = (p044z0.b) this.f.f2923a;
        if (bVar.j(typeface)) {
            bVar.h(false);
        }
    }
}
