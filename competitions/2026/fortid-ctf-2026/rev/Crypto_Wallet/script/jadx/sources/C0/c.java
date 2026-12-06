package C0;

import android.content.Context;
import android.graphics.Typeface;
import android.text.TextPaint;

/* JADX INFO: loaded from: classes.dex */
public final class c extends A.a {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ Context f65e;
    public final /* synthetic */ TextPaint f;
    public final /* synthetic */ A.a g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ d f66h;

    public c(d dVar, Context context, TextPaint textPaint, A.a aVar) {
        this.f66h = dVar;
        this.f65e = context;
        this.f = textPaint;
        this.g = aVar;
    }

    @Override // A.a
    public final void f0(int i2) {
        this.g.f0(i2);
    }

    @Override // A.a
    public final void g0(Typeface typeface, boolean z2) {
        this.f66h.g(this.f65e, this.f, typeface);
        this.g.g0(typeface, z2);
    }
}
