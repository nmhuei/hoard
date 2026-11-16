package r0;

import F0.d;
import F0.g;
import F0.i;
import F0.j;
import F0.k;
import I0.C0008i;
import K.J;
import android.animation.TimeInterpolator;
import android.animation.ValueAnimator;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.Rect;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.InsetDrawable;
import android.graphics.drawable.LayerDrawable;
import android.graphics.drawable.RippleDrawable;
import android.os.Build;
import android.util.AttributeSet;
import android.view.View;
import com.fortid.cryptowallet.R;
import com.google.android.material.card.MaterialCardView;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class c {

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public static final double f2966y = Math.cos(Math.toRadians(45.0d));

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public static final ColorDrawable f2967z;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final MaterialCardView f2968a;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final g f2969c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final g f2970d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f2971e;
    public int f;
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f2972h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public Drawable f2973i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public Drawable f2974j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public ColorStateList f2975k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public ColorStateList f2976l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public k f2977m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public ColorStateList f2978n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public RippleDrawable f2979o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public LayerDrawable f2980p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public g f2981q;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public boolean f2983s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public ValueAnimator f2984t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public final TimeInterpolator f2985u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public final int f2986v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public final int f2987w;
    public final Rect b = new Rect();

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public boolean f2982r = false;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public float f2988x = 0.0f;

    static {
        f2967z = Build.VERSION.SDK_INT <= 28 ? new ColorDrawable() : null;
    }

    public c(MaterialCardView materialCardView, AttributeSet attributeSet) {
        this.f2968a = materialCardView;
        g gVar = new g(materialCardView.getContext(), attributeSet, R.attr.materialCardViewStyle, R.style.Widget_MaterialComponents_CardView);
        this.f2969c = gVar;
        gVar.i(materialCardView.getContext());
        gVar.n();
        j jVarE = gVar.f105a.f91a.e();
        TypedArray typedArrayObtainStyledAttributes = materialCardView.getContext().obtainStyledAttributes(attributeSet, p016k0.a.b, R.attr.materialCardViewStyle, R.style.CardView);
        if (typedArrayObtainStyledAttributes.hasValue(3)) {
            float dimension = typedArrayObtainStyledAttributes.getDimension(3, 0.0f);
            jVarE.f128e = new F0.a(dimension);
            jVarE.f = new F0.a(dimension);
            jVarE.g = new F0.a(dimension);
            jVarE.f129h = new F0.a(dimension);
        }
        this.f2970d = new g();
        h(jVarE.a());
        this.f2985u = A.a.m0(materialCardView.getContext(), R.attr.motionEasingLinearInterpolator, p018l0.a.f2874a);
        this.f2986v = A.a.l0(materialCardView.getContext(), R.attr.motionDurationShort2, 300);
        this.f2987w = A.a.l0(materialCardView.getContext(), R.attr.motionDurationShort1, 300);
        typedArrayObtainStyledAttributes.recycle();
    }

    public static float b(A.a aVar, float f) {
        if (aVar instanceof i) {
            return (float) ((1.0d - f2966y) * ((double) f));
        }
        if (aVar instanceof d) {
            return f / 2.0f;
        }
        return 0.0f;
    }

    public final float a() {
        A.a aVar = this.f2977m.f134a;
        g gVar = this.f2969c;
        return Math.max(Math.max(b(aVar, gVar.g()), b(this.f2977m.b, gVar.f105a.f91a.f.a(gVar.f()))), Math.max(b(this.f2977m.f135c, gVar.f105a.f91a.g.a(gVar.f())), b(this.f2977m.f136d, gVar.f105a.f91a.f138h.a(gVar.f()))));
    }

    public final LayerDrawable c() {
        if (this.f2979o == null) {
            int[] iArr = D0.a.f78a;
            this.f2981q = new g(this.f2977m);
            this.f2979o = new RippleDrawable(this.f2975k, null, this.f2981q);
        }
        if (this.f2980p == null) {
            LayerDrawable layerDrawable = new LayerDrawable(new Drawable[]{this.f2979o, this.f2970d, this.f2974j});
            this.f2980p = layerDrawable;
            layerDrawable.setId(2, R.id.mtrl_card_checked_layer_id);
        }
        return this.f2980p;
    }

    public final b d(Drawable drawable) {
        int iCeil;
        int i2;
        MaterialCardView materialCardView = this.f2968a;
        if (materialCardView.getUseCompatPadding()) {
            int iCeil2 = (int) Math.ceil((materialCardView.getMaxCardElevation() * 1.5f) + (i() ? a() : 0.0f));
            iCeil = (int) Math.ceil(materialCardView.getMaxCardElevation() + (i() ? a() : 0.0f));
            i2 = iCeil2;
        } else {
            iCeil = 0;
            i2 = 0;
        }
        return new b(drawable, iCeil, i2, iCeil, i2);
    }

    public final void e(int i2, int i3) {
        int iCeil;
        int iCeil2;
        int i4;
        int i5;
        if (this.f2980p != null) {
            MaterialCardView materialCardView = this.f2968a;
            if (materialCardView.getUseCompatPadding()) {
                iCeil = (int) Math.ceil(((materialCardView.getMaxCardElevation() * 1.5f) + (i() ? a() : 0.0f)) * 2.0f);
                iCeil2 = (int) Math.ceil((materialCardView.getMaxCardElevation() + (i() ? a() : 0.0f)) * 2.0f);
            } else {
                iCeil = 0;
                iCeil2 = 0;
            }
            int i6 = this.g;
            int i7 = (i6 & 8388613) == 8388613 ? ((i2 - this.f2971e) - this.f) - iCeil2 : this.f2971e;
            int i8 = (i6 & 80) == 80 ? this.f2971e : ((i3 - this.f2971e) - this.f) - iCeil;
            int i9 = (i6 & 8388613) == 8388613 ? this.f2971e : ((i2 - this.f2971e) - this.f) - iCeil2;
            int i10 = (i6 & 80) == 80 ? ((i3 - this.f2971e) - this.f) - iCeil : this.f2971e;
            WeakHashMap weakHashMap = J.f401a;
            if (materialCardView.getLayoutDirection() == 1) {
                i5 = i9;
                i4 = i7;
            } else {
                i4 = i9;
                i5 = i7;
            }
            this.f2980p.setLayerInset(2, i5, i10, i4, i8);
        }
    }

    public final void f(boolean z2, boolean z3) {
        Drawable drawable = this.f2974j;
        if (drawable != null) {
            if (!z3) {
                drawable.setAlpha(z2 ? 255 : 0);
                this.f2988x = z2 ? 1.0f : 0.0f;
                return;
            }
            float f = z2 ? 1.0f : 0.0f;
            float f2 = z2 ? 1.0f - this.f2988x : this.f2988x;
            ValueAnimator valueAnimator = this.f2984t;
            if (valueAnimator != null) {
                valueAnimator.cancel();
                this.f2984t = null;
            }
            ValueAnimator valueAnimatorOfFloat = ValueAnimator.ofFloat(this.f2988x, f);
            this.f2984t = valueAnimatorOfFloat;
            valueAnimatorOfFloat.addUpdateListener(new C0008i(2, this));
            this.f2984t.setInterpolator(this.f2985u);
            this.f2984t.setDuration((long) ((z2 ? this.f2986v : this.f2987w) * f2));
            this.f2984t.start();
        }
    }

    public final void g(Drawable drawable) {
        if (drawable != null) {
            Drawable drawableMutate = drawable.mutate();
            this.f2974j = drawableMutate;
            drawableMutate.setTintList(this.f2976l);
            f(this.f2968a.f1732j, false);
        } else {
            this.f2974j = f2967z;
        }
        LayerDrawable layerDrawable = this.f2980p;
        if (layerDrawable != null) {
            layerDrawable.setDrawableByLayerId(R.id.mtrl_card_checked_layer_id, this.f2974j);
        }
    }

    public final void h(k kVar) {
        this.f2977m = kVar;
        g gVar = this.f2969c;
        gVar.setShapeAppearanceModel(kVar);
        gVar.f123v = !gVar.j();
        g gVar2 = this.f2970d;
        if (gVar2 != null) {
            gVar2.setShapeAppearanceModel(kVar);
        }
        g gVar3 = this.f2981q;
        if (gVar3 != null) {
            gVar3.setShapeAppearanceModel(kVar);
        }
    }

    public final boolean i() {
        MaterialCardView materialCardView = this.f2968a;
        return materialCardView.getPreventCornerOverlap() && this.f2969c.j() && materialCardView.getUseCompatPadding();
    }

    public final boolean j() {
        View view = this.f2968a;
        if (view.isClickable()) {
            return true;
        }
        while (view.isDuplicateParentStateEnabled() && (view.getParent() instanceof View)) {
            view = (View) view.getParent();
        }
        return view.isClickable();
    }

    public final void k() {
        Drawable drawable = this.f2973i;
        Drawable drawableC = j() ? c() : this.f2970d;
        this.f2973i = drawableC;
        if (drawable != drawableC) {
            MaterialCardView materialCardView = this.f2968a;
            if (materialCardView.getForeground() instanceof InsetDrawable) {
                ((InsetDrawable) materialCardView.getForeground()).setDrawable(drawableC);
            } else {
                materialCardView.setForeground(d(drawableC));
            }
        }
    }

    public final void l() {
        MaterialCardView materialCardView = this.f2968a;
        float cardViewRadius = 0.0f;
        float fA = ((materialCardView.getPreventCornerOverlap() && !this.f2969c.j()) || i()) ? a() : 0.0f;
        if (materialCardView.getPreventCornerOverlap() && materialCardView.getUseCompatPadding()) {
            cardViewRadius = (float) ((1.0d - f2966y) * ((double) materialCardView.getCardViewRadius()));
        }
        int i2 = (int) (fA - cardViewRadius);
        Rect rect = this.b;
        materialCardView.f2885c.set(rect.left + i2, rect.top + i2, rect.right + i2, rect.bottom + i2);
        B.i iVar = materialCardView.f2887e;
        if (!((p021n.a) iVar.f24c).getUseCompatPadding()) {
            iVar.L(0, 0, 0, 0);
            return;
        }
        p021n.b bVar = (p021n.b) ((Drawable) iVar.b);
        float f = bVar.f2891e;
        float f2 = bVar.f2888a;
        p021n.a aVar = (p021n.a) iVar.f24c;
        int iCeil = (int) Math.ceil(p021n.c.a(f, f2, aVar.getPreventCornerOverlap()));
        int iCeil2 = (int) Math.ceil(p021n.c.b(f, f2, aVar.getPreventCornerOverlap()));
        iVar.L(iCeil, iCeil2, iCeil, iCeil2);
    }

    public final void m() {
        boolean z2 = this.f2982r;
        MaterialCardView materialCardView = this.f2968a;
        if (!z2) {
            materialCardView.setBackgroundInternal(d(this.f2969c));
        }
        materialCardView.setForeground(d(this.f2973i));
    }
}
