package p013j;

import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.PorterDuff;
import android.graphics.PorterDuffColorFilter;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.LayerDrawable;
import android.util.TypedValue;
import com.fortid.cryptowallet.R;
import java.lang.ref.WeakReference;
import java.util.WeakHashMap;
import p007e0.p;
import p023o.h;
import p023o.i;
import p023o.k;
import p025p.a;

/* JADX INFO: loaded from: classes.dex */
public final class M0 {
    public static M0 g;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public WeakHashMap f2641a;
    public final WeakHashMap b = new WeakHashMap(0);

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public TypedValue f2642c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f2643d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public C0149t f2644e;
    public static final PorterDuff.Mode f = PorterDuff.Mode.SRC_IN;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static final L0 f2640h = new L0(6);

    public static synchronized M0 b() {
        try {
            if (g == null) {
                g = new M0();
            }
        } catch (Throwable th) {
            throw th;
        }
        return g;
    }

    public static synchronized PorterDuffColorFilter e(int i2, PorterDuff.Mode mode) {
        PorterDuffColorFilter porterDuffColorFilter;
        L0 l1 = f2640h;
        l1.getClass();
        int i3 = (31 + i2) * 31;
        porterDuffColorFilter = (PorterDuffColorFilter) l1.f(Integer.valueOf(mode.hashCode() + i3));
        if (porterDuffColorFilter == null) {
            porterDuffColorFilter = new PorterDuffColorFilter(i2, mode);
        }
        return porterDuffColorFilter;
    }

    public final Drawable a(Context context, int i2) {
        Drawable drawableNewDrawable;
        WeakReference weakReference;
        if (this.f2642c == null) {
            this.f2642c = new TypedValue();
        }
        TypedValue typedValue = this.f2642c;
        context.getResources().getValue(i2, typedValue, true);
        long j2 = (((long) typedValue.assetCookie) << 32) | ((long) typedValue.data);
        synchronized (this) {
            h hVar = (h) this.b.get(context);
            drawableNewDrawable = null;
            if (hVar != null && (weakReference = (WeakReference) hVar.b(j2)) != null) {
                Drawable.ConstantState constantState = (Drawable.ConstantState) weakReference.get();
                if (constantState != null) {
                    drawableNewDrawable = constantState.newDrawable(context.getResources());
                } else {
                    int iB = a.b(hVar.b, hVar.f2915d, j2);
                    if (iB >= 0) {
                        Object[] objArr = hVar.f2914c;
                        Object obj = objArr[iB];
                        Object obj2 = i.f2916a;
                        if (obj != obj2) {
                            objArr[iB] = obj2;
                            hVar.f2913a = true;
                        }
                    }
                }
            }
        }
        if (drawableNewDrawable != null) {
            return drawableNewDrawable;
        }
        LayerDrawable layerDrawableC = null;
        if (this.f2644e != null) {
            if (i2 == R.drawable.abc_cab_background_top_material) {
                layerDrawableC = new LayerDrawable(new Drawable[]{c(context, R.drawable.abc_cab_background_internal_bg), c(context, R.drawable.abc_cab_background_top_mtrl_alpha)});
            } else if (i2 == R.drawable.abc_ratingbar_material) {
                layerDrawableC = C0149t.c(this, context, R.dimen.abc_star_big);
            } else if (i2 == R.drawable.abc_ratingbar_indicator_material) {
                layerDrawableC = C0149t.c(this, context, R.dimen.abc_star_medium);
            } else if (i2 == R.drawable.abc_ratingbar_small_material) {
                layerDrawableC = C0149t.c(this, context, R.dimen.abc_star_small);
            }
        }
        if (layerDrawableC != null) {
            layerDrawableC.setChangingConfigurations(typedValue.changingConfigurations);
            synchronized (this) {
                try {
                    Drawable.ConstantState constantState2 = layerDrawableC.getConstantState();
                    if (constantState2 != null) {
                        h hVar2 = (h) this.b.get(context);
                        if (hVar2 == null) {
                            hVar2 = new h();
                            this.b.put(context, hVar2);
                        }
                        hVar2.d(j2, new WeakReference(constantState2));
                    }
                } catch (Throwable th) {
                    throw th;
                }
            }
        }
        return layerDrawableC;
    }

    public final synchronized Drawable c(Context context, int i2) {
        return d(context, i2, false);
    }

    public final synchronized Drawable d(Context context, int i2, boolean z2) {
        Drawable drawableA;
        try {
            if (!this.f2643d) {
                this.f2643d = true;
                Drawable drawableC = c(context, R.drawable.abc_vector_test);
                if (drawableC == null || (!(drawableC instanceof p) && !"android.graphics.drawable.VectorDrawable".equals(drawableC.getClass().getName()))) {
                    this.f2643d = false;
                    throw new IllegalStateException("This app has been built with an incorrect configuration. Please configure your build for VectorDrawableCompat.");
                }
            }
            drawableA = a(context, i2);
            if (drawableA == null) {
                drawableA = context.getDrawable(i2);
            }
            if (drawableA != null) {
                drawableA = g(context, i2, z2, drawableA);
            }
            if (drawableA != null) {
                AbstractC0137m0.a(drawableA);
            }
        } catch (Throwable th) {
            throw th;
        }
        return drawableA;
    }

    public final synchronized ColorStateList f(Context context, int i2) {
        ColorStateList colorStateList;
        k kVar;
        WeakHashMap weakHashMap = this.f2641a;
        ColorStateList colorStateListD = null;
        colorStateList = (weakHashMap == null || (kVar = (k) weakHashMap.get(context)) == null) ? null : (ColorStateList) kVar.b(i2);
        if (colorStateList == null) {
            C0149t c0149t = this.f2644e;
            if (c0149t != null) {
                colorStateListD = c0149t.d(context, i2);
            }
            if (colorStateListD != null) {
                if (this.f2641a == null) {
                    this.f2641a = new WeakHashMap();
                }
                k kVar2 = (k) this.f2641a.get(context);
                if (kVar2 == null) {
                    kVar2 = new k();
                    this.f2641a.put(context, kVar2);
                }
                kVar2.a(i2, colorStateListD);
            }
            colorStateList = colorStateListD;
        }
        return colorStateList;
    }

    /* JADX WARN: Code duplicated, block: B:46:0x00e8  */
    /* JADX WARN: Code duplicated, block: B:48:0x00f9  */
    public final Drawable g(Context context, int i2, boolean z2, Drawable drawable) {
        int i3;
        boolean z3;
        int iRound;
        Drawable drawableMutate;
        ColorStateList colorStateListF = f(context, i2);
        PorterDuff.Mode mode = null;
        if (colorStateListF != null) {
            Drawable drawableMutate2 = drawable.mutate();
            drawableMutate2.setTintList(colorStateListF);
            if (this.f2644e != null && i2 == R.drawable.abc_switch_thumb_material) {
                mode = PorterDuff.Mode.MULTIPLY;
            }
            if (mode == null) {
                return drawableMutate2;
            }
            drawableMutate2.setTintMode(mode);
            return drawableMutate2;
        }
        if (this.f2644e != null) {
            if (i2 == R.drawable.abc_seekbar_track_material) {
                LayerDrawable layerDrawable = (LayerDrawable) drawable;
                Drawable drawableFindDrawableByLayerId = layerDrawable.findDrawableByLayerId(android.R.id.background);
                int iC = R0.c(context, R.attr.colorControlNormal);
                PorterDuff.Mode mode2 = C0151u.b;
                C0149t.e(drawableFindDrawableByLayerId, iC, mode2);
                C0149t.e(layerDrawable.findDrawableByLayerId(android.R.id.secondaryProgress), R0.c(context, R.attr.colorControlNormal), mode2);
                C0149t.e(layerDrawable.findDrawableByLayerId(android.R.id.progress), R0.c(context, R.attr.colorControlActivated), mode2);
                return drawable;
            }
            if (i2 == R.drawable.abc_ratingbar_material || i2 == R.drawable.abc_ratingbar_indicator_material || i2 == R.drawable.abc_ratingbar_small_material) {
                LayerDrawable layerDrawable2 = (LayerDrawable) drawable;
                Drawable drawableFindDrawableByLayerId2 = layerDrawable2.findDrawableByLayerId(android.R.id.background);
                int iB = R0.b(context, R.attr.colorControlNormal);
                PorterDuff.Mode mode3 = C0151u.b;
                C0149t.e(drawableFindDrawableByLayerId2, iB, mode3);
                C0149t.e(layerDrawable2.findDrawableByLayerId(android.R.id.secondaryProgress), R0.c(context, R.attr.colorControlActivated), mode3);
                C0149t.e(layerDrawable2.findDrawableByLayerId(android.R.id.progress), R0.c(context, R.attr.colorControlActivated), mode3);
                return drawable;
            }
        }
        C0149t c0149t = this.f2644e;
        boolean z4 = false;
        if (c0149t != null) {
            PorterDuff.Mode mode4 = C0151u.b;
            if (C0149t.a(c0149t.f2789a, i2)) {
                i3 = R.attr.colorControlNormal;
            } else if (C0149t.a(c0149t.f2790c, i2)) {
                i3 = R.attr.colorControlActivated;
            } else {
                if (C0149t.a(c0149t.f2791d, i2)) {
                    mode4 = PorterDuff.Mode.MULTIPLY;
                } else {
                    if (i2 == R.drawable.abc_list_divider_mtrl_alpha) {
                        z3 = true;
                        iRound = Math.round(40.8f);
                        i3 = 16842800;
                    } else {
                        if (i2 != R.drawable.abc_dialog_material_background) {
                            i3 = 0;
                            z3 = false;
                        }
                        iRound = -1;
                    }
                    if (z3) {
                        drawableMutate = drawable.mutate();
                        drawableMutate.setColorFilter(C0151u.c(R0.c(context, i3), mode4));
                        if (iRound != -1) {
                            drawableMutate.setAlpha(iRound);
                        }
                        z4 = true;
                    }
                }
                i3 = 16842801;
            }
            z3 = true;
            iRound = -1;
            if (z3) {
                drawableMutate = drawable.mutate();
                drawableMutate.setColorFilter(C0151u.c(R0.c(context, i3), mode4));
                if (iRound != -1) {
                    drawableMutate.setAlpha(iRound);
                }
                z4 = true;
            }
        }
        if (z4 || !z2) {
            return drawable;
        }
        return null;
    }
}
