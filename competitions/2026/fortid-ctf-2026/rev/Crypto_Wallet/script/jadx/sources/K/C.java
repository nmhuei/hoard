package K;

import android.view.View;
import android.view.WindowInsets;

/* JADX INFO: loaded from: classes.dex */
public abstract class C {
    public static h0 a(View view) {
        WindowInsets rootWindowInsets = view.getRootWindowInsets();
        if (rootWindowInsets == null) {
            return null;
        }
        h0 h0VarG = h0.g(null, rootWindowInsets);
        f0 f0Var = h0VarG.f456a;
        f0Var.p(h0VarG);
        f0Var.d(view.getRootView());
        return h0VarG;
    }

    public static void b(View view, int i2, int i3) {
        view.setScrollIndicators(i2, i3);
    }
}
