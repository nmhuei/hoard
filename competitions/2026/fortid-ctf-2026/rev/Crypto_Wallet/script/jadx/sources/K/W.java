package K;

import android.graphics.Rect;
import android.util.Log;
import android.view.WindowInsets;
import java.lang.reflect.Constructor;
import java.lang.reflect.Field;

/* JADX INFO: loaded from: classes.dex */
public final class W extends Z {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static Field f422e = null;
    public static boolean f = false;
    public static Constructor g = null;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static boolean f423h = false;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public WindowInsets f424c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public C.d f425d;

    public W() {
        this.f424c = i();
    }

    private static WindowInsets i() {
        if (!f) {
            try {
                f422e = WindowInsets.class.getDeclaredField("CONSUMED");
            } catch (ReflectiveOperationException e2) {
                Log.i("WindowInsetsCompat", "Could not retrieve WindowInsets.CONSUMED field", e2);
            }
            f = true;
        }
        Field field = f422e;
        if (field != null) {
            try {
                WindowInsets windowInsets = (WindowInsets) field.get(null);
                if (windowInsets != null) {
                    return new WindowInsets(windowInsets);
                }
            } catch (ReflectiveOperationException e3) {
                Log.i("WindowInsetsCompat", "Could not get value from WindowInsets.CONSUMED field", e3);
            }
        }
        if (!f423h) {
            try {
                g = WindowInsets.class.getConstructor(Rect.class);
            } catch (ReflectiveOperationException e4) {
                Log.i("WindowInsetsCompat", "Could not retrieve WindowInsets(Rect) constructor", e4);
            }
            f423h = true;
        }
        Constructor constructor = g;
        if (constructor != null) {
            try {
                return (WindowInsets) constructor.newInstance(new Rect());
            } catch (ReflectiveOperationException e5) {
                Log.i("WindowInsetsCompat", "Could not invoke WindowInsets(Rect) constructor", e5);
            }
        }
        return null;
    }

    @Override // K.Z
    public h0 b() {
        a();
        h0 h0VarG = h0.g(null, this.f424c);
        C.d[] dVarArr = this.b;
        f0 f0Var = h0VarG.f456a;
        f0Var.o(dVarArr);
        f0Var.q(this.f425d);
        return h0VarG;
    }

    @Override // K.Z
    public void e(C.d dVar) {
        this.f425d = dVar;
    }

    @Override // K.Z
    public void g(C.d dVar) {
        WindowInsets windowInsets = this.f424c;
        if (windowInsets != null) {
            this.f424c = windowInsets.replaceSystemWindowInsets(dVar.f45a, dVar.b, dVar.f46c, dVar.f47d);
        }
    }

    public W(h0 h0Var) {
        super(h0Var);
        this.f424c = h0Var.f();
    }
}
