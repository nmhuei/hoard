package G0;

import G.h;
import I0.C0004e;
import I0.n;
import android.app.Activity;
import android.app.Application;
import android.content.Context;
import android.graphics.Typeface;
import android.os.Build;
import android.os.Handler;
import android.os.Trace;
import android.view.View;
import android.view.inputmethod.InputMethodManager;
import androidx.activity.j;
import androidx.activity.l;
import androidx.core.widget.NestedScrollView;
import androidx.emoji2.text.p;
import androidx.lifecycle.B;
import androidx.lifecycle.EnumC0088l;
import androidx.lifecycle.t;
import com.fortid.cryptowallet.MainActivity;
import com.google.android.material.carousel.CarouselLayoutManager;
import com.google.android.material.sidesheet.SideSheetBehavior;
import com.google.android.material.textfield.TextInputLayout;
import java.lang.reflect.Method;
import java.nio.MappedByteBuffer;
import p006e.AbstractActivityC0104h;

/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class f implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f181a;
    public final /* synthetic */ Object b;

    public /* synthetic */ f(int i2, Object obj) {
        this.f181a = i2;
        this.b = obj;
    }

    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r3v0 */
    /* JADX WARN: Type inference failed for: r3v17 */
    /* JADX WARN: Type inference failed for: r3v18, types: [java.lang.Object] */
    /* JADX WARN: Type inference failed for: r3v19 */
    /* JADX WARN: Type inference failed for: r3v20 */
    /* JADX WARN: Type inference failed for: r5v0 */
    /* JADX WARN: Type inference failed for: r5v10 */
    /* JADX WARN: Type inference failed for: r5v11 */
    /* JADX WARN: Type inference failed for: r5v12 */
    /* JADX WARN: Type inference failed for: r5v3 */
    /* JADX WARN: Type inference failed for: r5v4 */
    /* JADX WARN: Type inference failed for: r5v5, types: [java.lang.Object] */
    /* JADX WARN: Type inference failed for: r5v6 */
    @Override // java.lang.Runnable
    public final void run() {
        Object obj;
        ?? r5;
        ?? r3;
        p043z.a aVar = 2;
        Handler handler = null;
        Application application = 1;
        application = 1;
        switch (this.f181a) {
            case 0:
                g gVar = (g) this.b;
                gVar.f183c = false;
                SideSheetBehavior sideSheetBehavior = (SideSheetBehavior) gVar.f185e;
                P.f fVar = sideSheetBehavior.f1850i;
                if (fVar != null && fVar.f()) {
                    gVar.a(gVar.b);
                    return;
                } else {
                    if (sideSheetBehavior.f1849h == 2) {
                        sideSheetBehavior.r(gVar.b);
                        return;
                    }
                    return;
                }
            case 1:
                ((C0004e) this.b).t(true);
                return;
            case 2:
                n nVar = (n) this.b;
                boolean zIsPopupShowing = nVar.f315h.isPopupShowing();
                nVar.t(zIsPopupShowing);
                nVar.f320m = zIsPopupShowing;
                return;
            case 3:
                ((TextInputLayout) this.b).f1898d.requestLayout();
                return;
            case 4:
                ((AbstractActivityC0104h) this.b).invalidateOptionsMenu();
                return;
            case 5:
                j jVar = (j) this.b;
                Runnable runnable = jVar.b;
                if (runnable != null) {
                    runnable.run();
                    jVar.b = null;
                    return;
                }
                return;
            case 6:
                l.a((l) this.b);
                return;
            case 7:
                p pVar = (p) this.b;
                synchronized (pVar.f1214d) {
                    try {
                        if (pVar.f1216h == null) {
                            return;
                        }
                        try {
                            H.l lVarB = pVar.b();
                            int i2 = lVarB.f210e;
                            if (i2 == 2) {
                                synchronized (pVar.f1214d) {
                                }
                            }
                            if (i2 != 0) {
                                throw new RuntimeException("fetchFonts result is not OK. (" + i2 + ")");
                            }
                            try {
                                int i3 = h.f175a;
                                Trace.beginSection("EmojiCompat.FontRequestEmojiCompatConfig.buildTypeface");
                                F0.e eVar = pVar.f1213c;
                                Context context = pVar.f1212a;
                                eVar.getClass();
                                H.l[] lVarArr = {lVarB};
                                A.a aVar2 = C.h.f51a;
                                P.e.e("TypefaceCompat.createFromFontInfo");
                                try {
                                    Typeface typefaceV = C.h.f51a.v(context, lVarArr, 0);
                                    Trace.endSection();
                                    MappedByteBuffer mappedByteBufferE0 = A.a.e0(pVar.f1212a, lVarB.f207a);
                                    if (mappedByteBufferE0 == null || typefaceV == null) {
                                        throw new RuntimeException("Unable to open file.");
                                    }
                                    try {
                                        Trace.beginSection("EmojiCompat.MetadataRepo.create");
                                        H0.n nVar2 = new H0.n(typefaceV, P.e.O(mappedByteBufferE0));
                                        Trace.endSection();
                                        Trace.endSection();
                                        synchronized (pVar.f1214d) {
                                            try {
                                                P.e eVar2 = pVar.f1216h;
                                                if (eVar2 != null) {
                                                    eVar2.I(nVar2);
                                                }
                                            } catch (Throwable th) {
                                                throw th;
                                            }
                                            break;
                                        }
                                        pVar.a();
                                        return;
                                    } catch (Throwable th2) {
                                        int i4 = h.f175a;
                                        Trace.endSection();
                                        throw th2;
                                    }
                                } catch (Throwable th3) {
                                    Trace.endSection();
                                    throw th3;
                                }
                            } catch (Throwable th4) {
                                int i5 = h.f175a;
                                Trace.endSection();
                                throw th4;
                            }
                            break;
                        } catch (Throwable th5) {
                            synchronized (pVar.f1214d) {
                                try {
                                    P.e eVar3 = pVar.f1216h;
                                    if (eVar3 != null) {
                                        eVar3.F(th5);
                                    }
                                    pVar.a();
                                    return;
                                } catch (Throwable th6) {
                                    throw th6;
                                }
                            }
                        }
                    } catch (Throwable th7) {
                        throw th7;
                    }
                }
            case 8:
                B b = (B) this.b;
                T0.c.e(b, "this$0");
                int i6 = b.b;
                t tVar = b.f;
                if (i6 == 0) {
                    b.f1445c = true;
                    tVar.d(EnumC0088l.ON_PAUSE);
                }
                if (b.f1444a == 0 && b.f1445c) {
                    tVar.d(EnumC0088l.ON_STOP);
                    b.f1446d = true;
                    return;
                }
                return;
            case 9:
                ((com.google.android.material.timepicker.e) this.b).f();
                return;
            case 10:
                p012i0.a aVar3 = ((MainActivity) this.b).f1627x;
                if (aVar3 == null) {
                    T0.c.g();
                    throw null;
                }
                NestedScrollView nestedScrollView = aVar3.f2580i;
                nestedScrollView.u(0 - nestedScrollView.getScrollX(), 0 - nestedScrollView.getScrollY(), false);
                return;
            case 11:
                ((CarouselLayoutManager) this.b).l0();
                return;
            case 12:
                Activity activity = (Activity) this.b;
                if (activity.isFinishing()) {
                    return;
                }
                int i7 = Build.VERSION.SDK_INT;
                if (i7 >= 28) {
                    Class cls = p043z.b.f3496a;
                    activity.recreate();
                    return;
                }
                Class cls2 = p043z.b.f3496a;
                boolean z2 = i7 == 26 || i7 == 27;
                Method method = p043z.b.f;
                if ((!z2 || method != null) && (p043z.b.f3499e != null || p043z.b.f3498d != null)) {
                    try {
                        Object obj2 = p043z.b.f3497c.get(activity);
                        if (obj2 != null && (obj = p043z.b.b.get(activity)) != null) {
                            application = activity.getApplication();
                            aVar = new p043z.a(activity);
                            application.registerActivityLifecycleCallbacks(aVar);
                            handler = p043z.b.g;
                            handler.post(new H.a(aVar, 2, obj2));
                            if (i7 != 26 && i7 != 27) {
                                application = 0;
                            }
                            try {
                                if (application != 0) {
                                    try {
                                        Boolean bool = Boolean.FALSE;
                                        method.invoke(obj, obj2, null, null, 0, bool, null, null, bool, bool);
                                    } catch (Throwable th8) {
                                        th = th8;
                                        handler = handler;
                                        r3 = aVar;
                                        r5 = application;
                                        handler.post(new H.a(r5, 3, r3));
                                        throw th;
                                    }
                                } else {
                                    activity.recreate();
                                }
                                handler.post(new H.a(application, 3, aVar));
                                return;
                            } catch (Throwable th9) {
                                th = th9;
                                r3 = aVar;
                                r5 = application;
                            }
                        }
                    } catch (Throwable unused) {
                    }
                }
                activity.recreate();
                return;
            default:
                View view = (View) this.b;
                ((InputMethodManager) view.getContext().getSystemService(InputMethodManager.class)).showSoftInput(view, 1);
                return;
        }
    }
}
