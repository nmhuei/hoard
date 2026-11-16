package p007e0;

import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.graphics.Bitmap;
import android.graphics.Paint;
import android.graphics.PorterDuff;
import android.graphics.drawable.Drawable;

/* JADX INFO: loaded from: classes.dex */
public final class n extends Drawable.ConstantState {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f2289a;
    public m b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public ColorStateList f2290c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public PorterDuff.Mode f2291d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f2292e;
    public Bitmap f;
    public ColorStateList g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public PorterDuff.Mode f2293h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f2294i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f2295j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f2296k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public Paint f2297l;

    @Override // android.graphics.drawable.Drawable.ConstantState
    public int getChangingConfigurations() {
        return this.f2289a;
    }

    @Override // android.graphics.drawable.Drawable.ConstantState
    public final Drawable newDrawable() {
        return new p(this);
    }

    @Override // android.graphics.drawable.Drawable.ConstantState
    public final Drawable newDrawable(Resources resources) {
        return new p(this);
    }
}
