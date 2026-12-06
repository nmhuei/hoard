package F0;

import android.content.Context;
import android.content.res.TypedArray;
import android.graphics.RectF;
import android.util.AttributeSet;
import android.util.TypedValue;
import android.view.ContextThemeWrapper;

/* JADX INFO: loaded from: classes.dex */
public final class k {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public A.a f134a = new i();
    public A.a b = new i();

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public A.a f135c = new i();

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public A.a f136d = new i();

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public c f137e = new a(0.0f);
    public c f = new a(0.0f);
    public c g = new a(0.0f);

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public c f138h = new a(0.0f);

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public e f139i = new e(0);

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public e f140j = new e(0);

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public e f141k = new e(0);

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public e f142l = new e(0);

    public static j a(Context context, int i2, int i3, a aVar) {
        ContextThemeWrapper contextThemeWrapper = new ContextThemeWrapper(context, i2);
        if (i3 != 0) {
            contextThemeWrapper = new ContextThemeWrapper(contextThemeWrapper, i3);
        }
        TypedArray typedArrayObtainStyledAttributes = contextThemeWrapper.obtainStyledAttributes(p016k0.a.f2858x);
        try {
            int i4 = typedArrayObtainStyledAttributes.getInt(0, 0);
            int i5 = typedArrayObtainStyledAttributes.getInt(3, i4);
            int i6 = typedArrayObtainStyledAttributes.getInt(4, i4);
            int i7 = typedArrayObtainStyledAttributes.getInt(2, i4);
            int i8 = typedArrayObtainStyledAttributes.getInt(1, i4);
            c cVarC = c(typedArrayObtainStyledAttributes, 5, aVar);
            c cVarC2 = c(typedArrayObtainStyledAttributes, 8, cVarC);
            c cVarC3 = c(typedArrayObtainStyledAttributes, 9, cVarC);
            c cVarC4 = c(typedArrayObtainStyledAttributes, 7, cVarC);
            c cVarC5 = c(typedArrayObtainStyledAttributes, 6, cVarC);
            j jVar = new j();
            A.a aVarT = A.a.t(i5);
            jVar.f125a = aVarT;
            j.b(aVarT);
            jVar.f128e = cVarC2;
            A.a aVarT2 = A.a.t(i6);
            jVar.b = aVarT2;
            j.b(aVarT2);
            jVar.f = cVarC3;
            A.a aVarT3 = A.a.t(i7);
            jVar.f126c = aVarT3;
            j.b(aVarT3);
            jVar.g = cVarC4;
            A.a aVarT4 = A.a.t(i8);
            jVar.f127d = aVarT4;
            j.b(aVarT4);
            jVar.f129h = cVarC5;
            return jVar;
        } finally {
            typedArrayObtainStyledAttributes.recycle();
        }
    }

    public static j b(Context context, AttributeSet attributeSet, int i2, int i3) {
        a aVar = new a(0);
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, p016k0.a.f2852r, i2, i3);
        int resourceId = typedArrayObtainStyledAttributes.getResourceId(0, 0);
        int resourceId2 = typedArrayObtainStyledAttributes.getResourceId(1, 0);
        typedArrayObtainStyledAttributes.recycle();
        return a(context, resourceId, resourceId2, aVar);
    }

    public static c c(TypedArray typedArray, int i2, c cVar) {
        TypedValue typedValuePeekValue = typedArray.peekValue(i2);
        if (typedValuePeekValue == null) {
            return cVar;
        }
        int i3 = typedValuePeekValue.type;
        if (i3 == 5) {
            return new a(TypedValue.complexToDimensionPixelSize(typedValuePeekValue.data, typedArray.getResources().getDisplayMetrics()));
        }
        return i3 == 6 ? new h(typedValuePeekValue.getFraction(1.0f, 1.0f)) : cVar;
    }

    public final boolean d(RectF rectF) {
        boolean z2 = this.f142l.getClass().equals(e.class) && this.f140j.getClass().equals(e.class) && this.f139i.getClass().equals(e.class) && this.f141k.getClass().equals(e.class);
        float fA = this.f137e.a(rectF);
        return z2 && ((this.f.a(rectF) > fA ? 1 : (this.f.a(rectF) == fA ? 0 : -1)) == 0 && (this.f138h.a(rectF) > fA ? 1 : (this.f138h.a(rectF) == fA ? 0 : -1)) == 0 && (this.g.a(rectF) > fA ? 1 : (this.g.a(rectF) == fA ? 0 : -1)) == 0) && ((this.b instanceof i) && (this.f134a instanceof i) && (this.f135c instanceof i) && (this.f136d instanceof i));
    }

    public final j e() {
        j jVar = new j();
        jVar.f125a = this.f134a;
        jVar.b = this.b;
        jVar.f126c = this.f135c;
        jVar.f127d = this.f136d;
        jVar.f128e = this.f137e;
        jVar.f = this.f;
        jVar.g = this.g;
        jVar.f129h = this.f138h;
        jVar.f130i = this.f139i;
        jVar.f131j = this.f140j;
        jVar.f132k = this.f141k;
        jVar.f133l = this.f142l;
        return jVar;
    }
}
