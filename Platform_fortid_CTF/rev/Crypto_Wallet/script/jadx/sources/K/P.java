package K;

import android.view.View;
import android.view.ViewGroup;
import android.view.WindowInsets;
import android.view.animation.DecelerateInterpolator;
import android.view.animation.PathInterpolator;
import com.fortid.cryptowallet.R;
import java.util.List;

/* JADX INFO: loaded from: classes.dex */
public final class P extends U {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static final PathInterpolator f413e = new PathInterpolator(0.0f, 1.1f, 0.0f, 1.0f);
    public static final U.a f = new U.a();
    public static final DecelerateInterpolator g = new DecelerateInterpolator();

    public static void e(View view) {
        C0012d c0012dJ = j(view);
        if (c0012dJ != null) {
            ((View) c0012dJ.f443e).setTranslationY(0.0f);
            return;
        }
        if (view instanceof ViewGroup) {
            ViewGroup viewGroup = (ViewGroup) view;
            for (int i2 = 0; i2 < viewGroup.getChildCount(); i2++) {
                e(viewGroup.getChildAt(i2));
            }
        }
    }

    public static void f(View view, WindowInsets windowInsets, boolean z2) {
        C0012d c0012dJ = j(view);
        if (c0012dJ != null) {
            c0012dJ.b = windowInsets;
            if (!z2) {
                View view2 = (View) c0012dJ.f443e;
                int[] iArr = (int[]) c0012dJ.f;
                view2.getLocationOnScreen(iArr);
                z2 = true;
                c0012dJ.f441c = iArr[1];
            }
        }
        if (view instanceof ViewGroup) {
            ViewGroup viewGroup = (ViewGroup) view;
            for (int i2 = 0; i2 < viewGroup.getChildCount(); i2++) {
                f(viewGroup.getChildAt(i2), windowInsets, z2);
            }
        }
    }

    public static void g(View view, h0 h0Var, List list) {
        C0012d c0012dJ = j(view);
        if (c0012dJ != null) {
            c0012dJ.a(h0Var, list);
            return;
        }
        if (view instanceof ViewGroup) {
            ViewGroup viewGroup = (ViewGroup) view;
            for (int i2 = 0; i2 < viewGroup.getChildCount(); i2++) {
                g(viewGroup.getChildAt(i2), h0Var, list);
            }
        }
    }

    public static void h(View view, B.i iVar) {
        C0012d c0012dJ = j(view);
        if (c0012dJ != null) {
            View view2 = (View) c0012dJ.f443e;
            int[] iArr = (int[]) c0012dJ.f;
            view2.getLocationOnScreen(iArr);
            int i2 = c0012dJ.f441c - iArr[1];
            c0012dJ.f442d = i2;
            view2.setTranslationY(i2);
            return;
        }
        if (view instanceof ViewGroup) {
            ViewGroup viewGroup = (ViewGroup) view;
            for (int i3 = 0; i3 < viewGroup.getChildCount(); i3++) {
                h(viewGroup.getChildAt(i3), iVar);
            }
        }
    }

    public static WindowInsets i(View view, WindowInsets windowInsets) {
        return view.getTag(R.id.tag_on_apply_window_listener) != null ? windowInsets : view.onApplyWindowInsets(windowInsets);
    }

    public static C0012d j(View view) {
        Object tag = view.getTag(R.id.tag_window_insets_animation_callback);
        if (tag instanceof O) {
            return ((O) tag).f412a;
        }
        return null;
    }
}
