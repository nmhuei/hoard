package F0;

import android.content.res.ColorStateList;
import android.graphics.Paint;
import android.graphics.PorterDuff;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;

/* JADX INFO: loaded from: classes.dex */
public class f extends Drawable.ConstantState {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public k f91a;
    public p042y0.a b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public ColorStateList f92c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public ColorStateList f93d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public ColorStateList f94e;
    public PorterDuff.Mode f;
    public Rect g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final float f95h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public float f96i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public float f97j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f98k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public float f99l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public float f100m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public int f101n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public int f102o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final Paint.Style f103p;

    public f(k kVar) {
        this.f92c = null;
        this.f93d = null;
        this.f94e = null;
        this.f = PorterDuff.Mode.SRC_IN;
        this.g = null;
        this.f95h = 1.0f;
        this.f96i = 1.0f;
        this.f98k = 255;
        this.f99l = 0.0f;
        this.f100m = 0.0f;
        this.f101n = 0;
        this.f102o = 0;
        this.f103p = Paint.Style.FILL_AND_STROKE;
        this.f91a = kVar;
        this.b = null;
    }

    @Override // android.graphics.drawable.Drawable.ConstantState
    public final int getChangingConfigurations() {
        return 0;
    }

    @Override // android.graphics.drawable.Drawable.ConstantState
    public Drawable newDrawable() {
        g gVar = new g(this);
        gVar.f108e = true;
        return gVar;
    }

    public f(f fVar) {
        this.f92c = null;
        this.f93d = null;
        this.f94e = null;
        this.f = PorterDuff.Mode.SRC_IN;
        this.g = null;
        this.f95h = 1.0f;
        this.f96i = 1.0f;
        this.f98k = 255;
        this.f99l = 0.0f;
        this.f100m = 0.0f;
        this.f101n = 0;
        this.f102o = 0;
        this.f103p = Paint.Style.FILL_AND_STROKE;
        this.f91a = fVar.f91a;
        this.b = fVar.b;
        this.f97j = fVar.f97j;
        this.f92c = fVar.f92c;
        this.f93d = fVar.f93d;
        this.f = fVar.f;
        this.f94e = fVar.f94e;
        this.f98k = fVar.f98k;
        this.f95h = fVar.f95h;
        this.f102o = fVar.f102o;
        this.f96i = fVar.f96i;
        this.f99l = fVar.f99l;
        this.f100m = fVar.f100m;
        this.f101n = fVar.f101n;
        this.f103p = fVar.f103p;
        if (fVar.g != null) {
            this.g = new Rect(fVar.g);
        }
    }
}
