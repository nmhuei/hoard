package p013j;

import android.os.Build;
import java.lang.reflect.Method;

/* JADX INFO: loaded from: classes.dex */
public abstract class i1 {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static boolean f2732a;
    public static Method b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final boolean f2733c;

    static {
        f2733c = Build.VERSION.SDK_INT >= 27;
    }
}
