package p005d0;

import F0.e;
import android.animation.Animator;
import android.animation.AnimatorSet;
import android.animation.ObjectAnimator;
import android.graphics.PointF;
import android.graphics.Rect;
import android.view.View;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import java.util.HashMap;

/* JADX INFO: renamed from: d0.f, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0095f extends m {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public static final String[] f2026A = {"android:changeBounds:bounds", "android:changeBounds:clip", "android:changeBounds:parent", "android:changeBounds:windowX", "android:changeBounds:windowY"};

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public static final C0091b f2027B = new C0091b(PointF.class, "topLeft", 0);

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public static final C0091b f2028C = new C0091b(PointF.class, "bottomRight", 1);

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public static final C0091b f2029D = new C0091b(PointF.class, "bottomRight", 2);

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public static final C0091b f2030E = new C0091b(PointF.class, "topLeft", 3);
    public static final C0091b F = new C0091b(PointF.class, "position", 4);

    public static void I(u uVar) {
        View view = uVar.b;
        if (!view.isLaidOut() && view.getWidth() == 0 && view.getHeight() == 0) {
            return;
        }
        HashMap map = uVar.f2071a;
        map.put("android:changeBounds:bounds", new Rect(view.getLeft(), view.getTop(), view.getRight(), view.getBottom()));
        map.put("android:changeBounds:parent", uVar.b.getParent());
    }

    @Override // p005d0.m
    public final void d(u uVar) {
        I(uVar);
    }

    @Override // p005d0.m
    public final void g(u uVar) {
        I(uVar);
    }

    @Override // p005d0.m
    public final Animator k(FrameLayout frameLayout, u uVar, u uVar2) {
        int i2;
        Animator animatorA;
        if (uVar == null || uVar2 == null) {
            return null;
        }
        HashMap map = uVar.f2071a;
        HashMap map2 = uVar2.f2071a;
        ViewGroup viewGroup = (ViewGroup) map.get("android:changeBounds:parent");
        ViewGroup viewGroup2 = (ViewGroup) map2.get("android:changeBounds:parent");
        if (viewGroup == null || viewGroup2 == null) {
            return null;
        }
        Rect rect = (Rect) map.get("android:changeBounds:bounds");
        Rect rect2 = (Rect) map2.get("android:changeBounds:bounds");
        int i3 = rect.left;
        int i4 = rect2.left;
        int i5 = rect.top;
        int i6 = rect2.top;
        int i7 = rect.right;
        int i8 = rect2.right;
        int i9 = rect.bottom;
        int i10 = rect2.bottom;
        int i11 = i7 - i3;
        int i12 = i9 - i5;
        int i13 = i8 - i4;
        int i14 = i10 - i6;
        Rect rect3 = (Rect) map.get("android:changeBounds:clip");
        Rect rect4 = (Rect) map2.get("android:changeBounds:clip");
        if ((i11 == 0 || i12 == 0) && (i13 == 0 || i14 == 0)) {
            i2 = 0;
        } else {
            i2 = (i3 == i4 && i5 == i6) ? 0 : 1;
            if (i7 != i8 || i9 != i10) {
                i2++;
            }
        }
        if ((rect3 != null && !rect3.equals(rect4)) || (rect3 == null && rect4 != null)) {
            i2++;
        }
        if (i2 <= 0) {
            return null;
        }
        View view = uVar2.b;
        w.a(view, i3, i5, i7, i9);
        if (i2 == 2) {
            if (i11 == i13 && i12 == i14) {
                this.f2064v.getClass();
                animatorA = i.a(view, F, e.c(i3, i5, i4, i6));
            } else {
                C0094e c0094e = new C0094e(view);
                this.f2064v.getClass();
                ObjectAnimator objectAnimatorA = i.a(c0094e, f2027B, e.c(i3, i5, i4, i6));
                this.f2064v.getClass();
                ObjectAnimator objectAnimatorA2 = i.a(c0094e, f2028C, e.c(i7, i9, i8, i10));
                AnimatorSet animatorSet = new AnimatorSet();
                animatorSet.playTogether(objectAnimatorA, objectAnimatorA2);
                animatorSet.addListener(new C0092c(c0094e));
                animatorA = animatorSet;
            }
        } else if (i3 == i4 && i5 == i6) {
            this.f2064v.getClass();
            animatorA = i.a(view, f2029D, e.c(i7, i9, i8, i10));
        } else {
            this.f2064v.getClass();
            animatorA = i.a(view, f2030E, e.c(i3, i5, i4, i6));
        }
        if (view.getParent() instanceof ViewGroup) {
            ViewGroup viewGroup3 = (ViewGroup) view.getParent();
            P.e.W(viewGroup3, true);
            o().a(new C0093d(viewGroup3));
        }
        return animatorA;
    }

    @Override // p005d0.m
    public final String[] q() {
        return f2026A;
    }
}
