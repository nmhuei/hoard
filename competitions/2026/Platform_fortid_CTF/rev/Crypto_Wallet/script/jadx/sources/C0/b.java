package C0;

import android.graphics.Typeface;

/* JADX INFO: loaded from: classes.dex */
public final class b extends B.b {

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ A.a f63h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final /* synthetic */ d f64i;

    public b(d dVar, A.a aVar) {
        this.f64i = dVar;
        this.f63h = aVar;
    }

    @Override // B.b
    public final void g(int i2) {
        this.f64i.f76m = true;
        this.f63h.f0(i2);
    }

    @Override // B.b
    public final void h(Typeface typeface) {
        d dVar = this.f64i;
        dVar.f77n = Typeface.create(typeface, dVar.f68c);
        dVar.f76m = true;
        this.f63h.g0(dVar.f77n, false);
    }
}
