package p007e0;

import android.content.res.ColorStateList;
import android.graphics.drawable.Animatable2;
import android.graphics.drawable.Drawable;
import p033t0.a;
import p033t0.c;

/* JADX INFO: loaded from: classes.dex */
public final class b extends Animatable2.AnimationCallback {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ a f2247a;

    public b(a aVar) {
        this.f2247a = aVar;
    }

    @Override // android.graphics.drawable.Animatable2.AnimationCallback
    public final void onAnimationEnd(Drawable drawable) {
        ColorStateList colorStateList = this.f2247a.b.f3191o;
        if (colorStateList != null) {
            drawable.setTintList(colorStateList);
        }
    }

    @Override // android.graphics.drawable.Animatable2.AnimationCallback
    public final void onAnimationStart(Drawable drawable) {
        c cVar = this.f2247a.b;
        ColorStateList colorStateList = cVar.f3191o;
        if (colorStateList != null) {
            drawable.setTint(colorStateList.getColorForState(cVar.f3195s, colorStateList.getDefaultColor()));
        }
    }
}
