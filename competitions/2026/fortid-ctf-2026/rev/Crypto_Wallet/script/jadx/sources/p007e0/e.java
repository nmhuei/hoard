package p007e0;

import android.content.res.Resources;
import android.graphics.drawable.Drawable;

/* JADX INFO: loaded from: classes.dex */
public final class e extends Drawable.ConstantState {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Drawable.ConstantState f2252a;

    public e(Drawable.ConstantState constantState) {
        this.f2252a = constantState;
    }

    @Override // android.graphics.drawable.Drawable.ConstantState
    public final boolean canApplyTheme() {
        return this.f2252a.canApplyTheme();
    }

    @Override // android.graphics.drawable.Drawable.ConstantState
    public final int getChangingConfigurations() {
        return this.f2252a.getChangingConfigurations();
    }

    @Override // android.graphics.drawable.Drawable.ConstantState
    public final Drawable newDrawable() {
        f fVar = new f(null);
        Drawable drawableNewDrawable = this.f2252a.newDrawable();
        fVar.f2256a = drawableNewDrawable;
        drawableNewDrawable.setCallback(fVar.f);
        return fVar;
    }

    @Override // android.graphics.drawable.Drawable.ConstantState
    public final Drawable newDrawable(Resources resources) {
        f fVar = new f(null);
        Drawable drawableNewDrawable = this.f2252a.newDrawable(resources);
        fVar.f2256a = drawableNewDrawable;
        drawableNewDrawable.setCallback(fVar.f);
        return fVar;
    }

    @Override // android.graphics.drawable.Drawable.ConstantState
    public final Drawable newDrawable(Resources resources, Resources.Theme theme) {
        f fVar = new f(null);
        Drawable drawableNewDrawable = this.f2252a.newDrawable(resources, theme);
        fVar.f2256a = drawableNewDrawable;
        drawableNewDrawable.setCallback(fVar.f);
        return fVar;
    }
}
