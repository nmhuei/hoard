package H;

import Z.i0;
import android.content.Context;
import android.content.pm.PackageManager;
import android.graphics.Typeface;
import android.os.Build;
import android.os.Trace;
import java.util.List;
import java.util.concurrent.LinkedBlockingDeque;
import java.util.concurrent.ThreadPoolExecutor;
import java.util.concurrent.TimeUnit;

/* JADX INFO: loaded from: classes.dex */
public abstract class j {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final i0 f203a = new i0(16);
    public static final ThreadPoolExecutor b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final Object f204c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static final p023o.j f205d;

    static {
        ThreadPoolExecutor threadPoolExecutor = new ThreadPoolExecutor(0, 1, 10000, TimeUnit.MILLISECONDS, new LinkedBlockingDeque(), new n());
        threadPoolExecutor.allowCoreThreadTimeOut(true);
        b = threadPoolExecutor;
        f204c = new Object();
        f205d = new p023o.j(0);
    }

    public static String a(List list, int i2) {
        StringBuilder sb = new StringBuilder();
        for (int i3 = 0; i3 < list.size(); i3++) {
            sb.append(((f) list.get(i3)).f196e);
            sb.append("-");
            sb.append(i2);
            if (i3 < list.size() - 1) {
                sb.append(";");
            }
        }
        return sb.toString();
    }

    public static i b(String str, Context context, List list, int i2) {
        int i3;
        Typeface typefaceV;
        P.e.e("getFontSync");
        i0 i0Var = f203a;
        try {
            Typeface typeface = (Typeface) i0Var.f(str);
            if (typeface != null) {
                i iVar = new i(typeface);
                Trace.endSection();
                return iVar;
            }
            try {
                k kVarA = e.a(context, list);
                int i4 = kVarA.f206a;
                List list2 = (List) kVarA.b;
                if (i4 == 0) {
                    l[] lVarArr = (l[]) list2.get(0);
                    if (lVarArr == null || lVarArr.length == 0) {
                        i3 = 1;
                    } else {
                        int length = lVarArr.length;
                        int i5 = 0;
                        while (true) {
                            if (i5 >= length) {
                                i3 = 0;
                                break;
                            }
                            int i6 = lVarArr[i5].f210e;
                            if (i6 != 0) {
                                if (i6 >= 0) {
                                    i3 = i6;
                                    break;
                                }
                                i3 = -3;
                                break;
                            }
                            i5++;
                        }
                    }
                } else {
                    if (i4 != 1) {
                        i3 = -3;
                        break;
                    }
                    i3 = -2;
                }
                if (i3 != 0) {
                    i iVar2 = new i(i3);
                    Trace.endSection();
                    return iVar2;
                }
                if (list2.size() <= 1 || Build.VERSION.SDK_INT < 29) {
                    l[] lVarArr2 = (l[]) list2.get(0);
                    A.a aVar = C.h.f51a;
                    P.e.e("TypefaceCompat.createFromFontInfo");
                    try {
                        typefaceV = C.h.f51a.v(context, lVarArr2, i2);
                        Trace.endSection();
                    } catch (Throwable th) {
                        Trace.endSection();
                        throw th;
                    }
                } else {
                    A.a aVar2 = C.h.f51a;
                    P.e.e("TypefaceCompat.createFromFontInfoWithFallback");
                    try {
                        typefaceV = C.h.f51a.w(context, list2, i2);
                        Trace.endSection();
                    } catch (Throwable th2) {
                        Trace.endSection();
                        throw th2;
                    }
                }
                if (typefaceV == null) {
                    i iVar3 = new i(-3);
                    Trace.endSection();
                    return iVar3;
                }
                i0Var.j(str, typefaceV);
                i iVar4 = new i(typefaceV);
                Trace.endSection();
                return iVar4;
            } catch (PackageManager.NameNotFoundException unused) {
                i iVar5 = new i(-1);
                Trace.endSection();
                return iVar5;
            }
        } catch (Throwable th3) {
            Trace.endSection();
            throw th3;
        }
    }
}
