package p028q0;

import D0.a;
import F0.f;
import F0.g;
import F0.k;
import F0.v;
import K.J;
import android.content.res.ColorStateList;
import android.graphics.PorterDuff;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.InsetDrawable;
import android.graphics.drawable.LayerDrawable;
import android.graphics.drawable.RippleDrawable;
import com.fortid.cryptowallet.R;
import com.google.android.material.button.MaterialButton;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final MaterialButton f2943a;
    public k b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f2944c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f2945d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f2946e;
    public int f;
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f2947h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public PorterDuff.Mode f2948i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public ColorStateList f2949j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public ColorStateList f2950k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public ColorStateList f2951l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public g f2952m;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f2956q;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public RippleDrawable f2958s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public int f2959t;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public boolean f2953n = false;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public boolean f2954o = false;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public boolean f2955p = false;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public boolean f2957r = true;

    public c(MaterialButton materialButton, k kVar) {
        this.f2943a = materialButton;
        this.b = kVar;
    }

    public final v a() {
        RippleDrawable rippleDrawable = this.f2958s;
        if (rippleDrawable == null || rippleDrawable.getNumberOfLayers() <= 1) {
            return null;
        }
        return this.f2958s.getNumberOfLayers() > 2 ? (v) this.f2958s.getDrawable(2) : (v) this.f2958s.getDrawable(1);
    }

    public final g b(boolean z2) {
        RippleDrawable rippleDrawable = this.f2958s;
        if (rippleDrawable == null || rippleDrawable.getNumberOfLayers() <= 0) {
            return null;
        }
        return (g) ((LayerDrawable) ((InsetDrawable) this.f2958s.getDrawable(0)).getDrawable()).getDrawable(!z2 ? 1 : 0);
    }

    public final void c(k kVar) {
        this.b = kVar;
        if (b(false) != null) {
            b(false).setShapeAppearanceModel(kVar);
        }
        if (b(true) != null) {
            b(true).setShapeAppearanceModel(kVar);
        }
        if (a() != null) {
            a().setShapeAppearanceModel(kVar);
        }
    }

    public final void d(int i2, int i3) {
        WeakHashMap weakHashMap = J.f401a;
        MaterialButton materialButton = this.f2943a;
        int paddingStart = materialButton.getPaddingStart();
        int paddingTop = materialButton.getPaddingTop();
        int paddingEnd = materialButton.getPaddingEnd();
        int paddingBottom = materialButton.getPaddingBottom();
        int i4 = this.f2946e;
        int i5 = this.f;
        this.f = i3;
        this.f2946e = i2;
        if (!this.f2954o) {
            e();
        }
        materialButton.setPaddingRelative(paddingStart, (paddingTop + i2) - i4, paddingEnd, (paddingBottom + i3) - i5);
    }

    public final void e() {
        g gVar = new g(this.b);
        MaterialButton materialButton = this.f2943a;
        gVar.i(materialButton.getContext());
        gVar.setTintList(this.f2949j);
        PorterDuff.Mode mode = this.f2948i;
        if (mode != null) {
            gVar.setTintMode(mode);
        }
        float f = this.f2947h;
        ColorStateList colorStateList = this.f2950k;
        gVar.f105a.f97j = f;
        gVar.invalidateSelf();
        f fVar = gVar.f105a;
        if (fVar.f93d != colorStateList) {
            fVar.f93d = colorStateList;
            gVar.onStateChange(gVar.getState());
        }
        g gVar2 = new g(this.b);
        gVar2.setTint(0);
        float f2 = this.f2947h;
        int iE = this.f2953n ? p015k.c.e(materialButton, R.attr.colorSurface) : 0;
        gVar2.f105a.f97j = f2;
        gVar2.invalidateSelf();
        ColorStateList colorStateListValueOf = ColorStateList.valueOf(iE);
        f fVar2 = gVar2.f105a;
        if (fVar2.f93d != colorStateListValueOf) {
            fVar2.f93d = colorStateListValueOf;
            gVar2.onStateChange(gVar2.getState());
        }
        g gVar3 = new g(this.b);
        this.f2952m = gVar3;
        gVar3.setTint(-1);
        RippleDrawable rippleDrawable = new RippleDrawable(a.a(this.f2951l), new InsetDrawable((Drawable) new LayerDrawable(new Drawable[]{gVar2, gVar}), this.f2944c, this.f2946e, this.f2945d, this.f), this.f2952m);
        this.f2958s = rippleDrawable;
        materialButton.setInternalBackground(rippleDrawable);
        g gVarB = b(false);
        if (gVarB != null) {
            gVarB.k(this.f2959t);
            gVarB.setState(materialButton.getDrawableState());
        }
    }

    public final void f() {
        g gVarB = b(false);
        g gVarB2 = b(true);
        if (gVarB != null) {
            float f = this.f2947h;
            ColorStateList colorStateList = this.f2950k;
            gVarB.f105a.f97j = f;
            gVarB.invalidateSelf();
            f fVar = gVarB.f105a;
            if (fVar.f93d != colorStateList) {
                fVar.f93d = colorStateList;
                gVarB.onStateChange(gVarB.getState());
            }
            if (gVarB2 != null) {
                float f2 = this.f2947h;
                int iE = this.f2953n ? p015k.c.e(this.f2943a, R.attr.colorSurface) : 0;
                gVarB2.f105a.f97j = f2;
                gVarB2.invalidateSelf();
                ColorStateList colorStateListValueOf = ColorStateList.valueOf(iE);
                f fVar2 = gVarB2.f105a;
                if (fVar2.f93d != colorStateListValueOf) {
                    fVar2.f93d = colorStateListValueOf;
                    gVarB2.onStateChange(gVarB2.getState());
                }
            }
        }
    }
}
