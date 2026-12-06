package K;

import android.os.Build;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsAnimation;
import android.view.WindowInsetsAnimation$Callback;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;

/* JADX INFO: loaded from: classes.dex */
public final class S extends WindowInsetsAnimation$Callback {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final C0012d f414a;
    public List b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public ArrayList f415c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final HashMap f416d;

    public S(C0012d c0012d) {
        super(0);
        this.f416d = new HashMap();
        this.f414a = c0012d;
    }

    public final V a(WindowInsetsAnimation windowInsetsAnimation) {
        V v2 = (V) this.f416d.get(windowInsetsAnimation);
        if (v2 == null) {
            v2 = new V(0, null, 0L);
            if (Build.VERSION.SDK_INT >= 30) {
                v2.f421a = new T(windowInsetsAnimation);
            }
            this.f416d.put(windowInsetsAnimation, v2);
        }
        return v2;
    }

    public final void onEnd(WindowInsetsAnimation windowInsetsAnimation) {
        C0012d c0012d = this.f414a;
        a(windowInsetsAnimation);
        ((View) c0012d.f443e).setTranslationY(0.0f);
        this.f416d.remove(windowInsetsAnimation);
    }

    public final void onPrepare(WindowInsetsAnimation windowInsetsAnimation) {
        C0012d c0012d = this.f414a;
        a(windowInsetsAnimation);
        View view = (View) c0012d.f443e;
        int[] iArr = (int[]) c0012d.f;
        view.getLocationOnScreen(iArr);
        c0012d.f441c = iArr[1];
    }

    public final WindowInsets onProgress(WindowInsets windowInsets, List list) {
        ArrayList arrayList = this.f415c;
        if (arrayList == null) {
            ArrayList arrayList2 = new ArrayList(list.size());
            this.f415c = arrayList2;
            this.b = Collections.unmodifiableList(arrayList2);
        } else {
            arrayList.clear();
        }
        for (int size = list.size() - 1; size >= 0; size--) {
            WindowInsetsAnimation windowInsetsAnimationJ = Q.j(list.get(size));
            V vA = a(windowInsetsAnimationJ);
            vA.f421a.d(windowInsetsAnimationJ.getFraction());
            this.f415c.add(vA);
        }
        C0012d c0012d = this.f414a;
        h0 h0VarG = h0.g(null, windowInsets);
        c0012d.a(h0VarG, this.b);
        return h0VarG.f();
    }

    public final WindowInsetsAnimation.Bounds onStart(WindowInsetsAnimation windowInsetsAnimation, WindowInsetsAnimation.Bounds bounds) {
        C0012d c0012d = this.f414a;
        a(windowInsetsAnimation);
        C.d dVarC = C.d.c(bounds.getLowerBound());
        C.d dVarC2 = C.d.c(bounds.getUpperBound());
        View view = (View) c0012d.f443e;
        int[] iArr = (int[]) c0012d.f;
        view.getLocationOnScreen(iArr);
        int i2 = c0012d.f441c - iArr[1];
        c0012d.f442d = i2;
        view.setTranslationY(i2);
        Q.m();
        return Q.h(dVarC.d(), dVarC2.d());
    }
}
