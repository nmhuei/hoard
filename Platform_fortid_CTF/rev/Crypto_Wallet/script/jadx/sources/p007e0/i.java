package p007e0;

import B.d;
import android.content.res.ColorStateList;
import android.graphics.Paint;

/* JADX INFO: loaded from: classes.dex */
public final class i extends l {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public d f2257d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public float f2258e;
    public d f;
    public float g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public float f2259h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public float f2260i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public float f2261j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public float f2262k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public Paint.Cap f2263l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public Paint.Join f2264m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public float f2265n;

    @Override // p007e0.k
    public final boolean a() {
        return this.f.d() || this.f2257d.d();
    }

    /* JADX WARN: Code duplicated, block: B:7:0x001e  */
    @Override // p007e0.k
    public final boolean b(int[] iArr) {
        boolean z2;
        d dVar = this.f;
        boolean z3 = false;
        if (dVar.d()) {
            ColorStateList colorStateList = (ColorStateList) dVar.f13c;
            int colorForState = colorStateList.getColorForState(iArr, colorStateList.getDefaultColor());
            if (colorForState != dVar.f12a) {
                dVar.f12a = colorForState;
                z2 = true;
            } else {
                z2 = false;
            }
        } else {
            z2 = false;
        }
        d dVar2 = this.f2257d;
        if (dVar2.d()) {
            ColorStateList colorStateList2 = (ColorStateList) dVar2.f13c;
            int colorForState2 = colorStateList2.getColorForState(iArr, colorStateList2.getDefaultColor());
            if (colorForState2 != dVar2.f12a) {
                dVar2.f12a = colorForState2;
                z3 = true;
            }
        }
        return z2 | z3;
    }

    public float getFillAlpha() {
        return this.f2259h;
    }

    public int getFillColor() {
        return this.f.f12a;
    }

    public float getStrokeAlpha() {
        return this.g;
    }

    public int getStrokeColor() {
        return this.f2257d.f12a;
    }

    public float getStrokeWidth() {
        return this.f2258e;
    }

    public float getTrimPathEnd() {
        return this.f2261j;
    }

    public float getTrimPathOffset() {
        return this.f2262k;
    }

    public float getTrimPathStart() {
        return this.f2260i;
    }

    public void setFillAlpha(float f) {
        this.f2259h = f;
    }

    public void setFillColor(int i2) {
        this.f.f12a = i2;
    }

    public void setStrokeAlpha(float f) {
        this.g = f;
    }

    public void setStrokeColor(int i2) {
        this.f2257d.f12a = i2;
    }

    public void setStrokeWidth(float f) {
        this.f2258e = f;
    }

    public void setTrimPathEnd(float f) {
        this.f2261j = f;
    }

    public void setTrimPathOffset(float f) {
        this.f2262k = f;
    }

    public void setTrimPathStart(float f) {
        this.f2260i = f;
    }
}
