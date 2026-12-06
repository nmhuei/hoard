package p006e;

import C.d;
import K.AbstractC0033z;
import K.C;
import K.InterfaceC0023o;
import K.J;
import K.W;
import K.X;
import K.Y;
import K.Z;
import K.h0;
import android.content.Context;
import android.graphics.Rect;
import android.os.Build;
import android.util.Log;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowInsets;
import android.widget.FrameLayout;
import androidx.appcompat.widget.ActionBarContextView;
import com.fortid.cryptowallet.R;
import java.lang.reflect.Method;
import java.util.WeakHashMap;
import p011i.m;
import p011i.x;
import p013j.InterfaceC0131j0;
import p013j.h1;
import p013j.i1;

/* JADX INFO: loaded from: classes.dex */
public final class p implements InterfaceC0023o, InterfaceC0131j0, x {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2168a;
    public final /* synthetic */ z b;

    public /* synthetic */ p(z zVar, int i2) {
        this.f2168a = i2;
        this.b = zVar;
    }

    @Override // p011i.x
    public void a(m mVar, boolean z2) {
        y yVar;
        switch (this.f2168a) {
            case 2:
                this.b.q(mVar);
                break;
            default:
                m mVarK = mVar.k();
                int i2 = 0;
                boolean z3 = mVarK != mVar;
                if (z3) {
                    mVar = mVarK;
                }
                z zVar = this.b;
                y[] yVarArr = zVar.f2205L;
                int length = yVarArr != null ? yVarArr.length : 0;
                while (true) {
                    if (i2 >= length) {
                        yVar = null;
                    } else {
                        yVar = yVarArr[i2];
                        if (yVar == null || yVar.f2183h != mVar) {
                            i2++;
                        }
                    }
                }
                if (yVar != null) {
                    if (!z3) {
                        zVar.r(yVar, z2);
                    } else {
                        zVar.p(yVar.f2179a, yVar, mVarK);
                        zVar.r(yVar, true);
                    }
                }
                break;
        }
    }

    @Override // K.InterfaceC0023o
    public h0 b(View view, h0 h0Var) {
        int i2;
        boolean z2;
        h0 h0VarB;
        Z x2;
        boolean z3;
        int iD = h0Var.d();
        z zVar = this.b;
        zVar.getClass();
        int iD2 = h0Var.d();
        ActionBarContextView actionBarContextView = zVar.f2238v;
        if (actionBarContextView == null || !(actionBarContextView.getLayoutParams() instanceof ViewGroup.MarginLayoutParams)) {
            i2 = 0;
            z2 = false;
        } else {
            ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) zVar.f2238v.getLayoutParams();
            boolean z4 = true;
            if (zVar.f2238v.isShown()) {
                if (zVar.f2222c0 == null) {
                    zVar.f2222c0 = new Rect();
                    zVar.f2223d0 = new Rect();
                }
                Rect rect = zVar.f2222c0;
                Rect rect2 = zVar.f2223d0;
                rect.set(h0Var.b(), h0Var.d(), h0Var.c(), h0Var.a());
                ViewGroup viewGroup = zVar.f2195A;
                if (Build.VERSION.SDK_INT >= 29) {
                    boolean z5 = i1.f2732a;
                    h1.a(viewGroup, rect, rect2);
                } else {
                    if (!i1.f2732a) {
                        i1.f2732a = true;
                        try {
                            Method declaredMethod = View.class.getDeclaredMethod("computeFitSystemWindows", Rect.class, Rect.class);
                            i1.b = declaredMethod;
                            if (!declaredMethod.isAccessible()) {
                                i1.b.setAccessible(true);
                            }
                        } catch (NoSuchMethodException unused) {
                            Log.d("ViewUtils", "Could not find method computeFitSystemWindows. Oh well.");
                        }
                    }
                    Method method = i1.b;
                    if (method != null) {
                        try {
                            method.invoke(viewGroup, rect, rect2);
                        } catch (Exception e2) {
                            Log.d("ViewUtils", "Could not invoke computeFitSystemWindows", e2);
                        }
                    }
                }
                int i3 = rect.top;
                int i4 = rect.left;
                int i5 = rect.right;
                ViewGroup viewGroup2 = zVar.f2195A;
                WeakHashMap weakHashMap = J.f401a;
                h0 h0VarA = C.a(viewGroup2);
                int iB = h0VarA == null ? 0 : h0VarA.b();
                int iC = h0VarA == null ? 0 : h0VarA.c();
                if (marginLayoutParams.topMargin == i3 && marginLayoutParams.leftMargin == i4 && marginLayoutParams.rightMargin == i5) {
                    z3 = false;
                } else {
                    marginLayoutParams.topMargin = i3;
                    marginLayoutParams.leftMargin = i4;
                    marginLayoutParams.rightMargin = i5;
                    z3 = true;
                }
                Context context = zVar.f2227k;
                if (i3 <= 0 || zVar.f2197C != null) {
                    View view2 = zVar.f2197C;
                    if (view2 != null) {
                        ViewGroup.MarginLayoutParams marginLayoutParams2 = (ViewGroup.MarginLayoutParams) view2.getLayoutParams();
                        int i6 = marginLayoutParams2.height;
                        int i7 = marginLayoutParams.topMargin;
                        if (i6 != i7 || marginLayoutParams2.leftMargin != iB || marginLayoutParams2.rightMargin != iC) {
                            marginLayoutParams2.height = i7;
                            marginLayoutParams2.leftMargin = iB;
                            marginLayoutParams2.rightMargin = iC;
                            zVar.f2197C.setLayoutParams(marginLayoutParams2);
                        }
                    }
                } else {
                    View view3 = new View(context);
                    zVar.f2197C = view3;
                    view3.setVisibility(8);
                    FrameLayout.LayoutParams layoutParams = new FrameLayout.LayoutParams(-1, marginLayoutParams.topMargin, 51);
                    layoutParams.leftMargin = iB;
                    layoutParams.rightMargin = iC;
                    zVar.f2195A.addView(zVar.f2197C, -1, layoutParams);
                }
                View view4 = zVar.f2197C;
                z4 = view4 != null;
                if (z4 && view4.getVisibility() != 0) {
                    View view5 = zVar.f2197C;
                    view5.setBackgroundColor((view5.getWindowSystemUiVisibility() & 8192) != 0 ? context.getColor(R.color.abc_decor_view_status_guard_light) : context.getColor(R.color.abc_decor_view_status_guard));
                }
                if (!zVar.f2201H && z4) {
                    iD2 = 0;
                }
                z2 = z4;
                z4 = z3;
                i2 = 0;
            } else {
                i2 = 0;
                if (marginLayoutParams.topMargin != 0) {
                    marginLayoutParams.topMargin = 0;
                    z2 = false;
                } else {
                    z2 = false;
                    z4 = false;
                }
            }
            if (z4) {
                zVar.f2238v.setLayoutParams(marginLayoutParams);
            }
        }
        View view6 = zVar.f2197C;
        if (view6 != null) {
            view6.setVisibility(z2 ? i2 : 8);
        }
        if (iD != iD2) {
            int iB2 = h0Var.b();
            int iC2 = h0Var.c();
            int iA = h0Var.a();
            int i8 = Build.VERSION.SDK_INT;
            if (i8 >= 30) {
                x2 = new Y(h0Var);
            } else {
                x2 = i8 >= 29 ? new X(h0Var) : new W(h0Var);
            }
            x2.g(d.b(iB2, iD2, iC2, iA));
            h0VarB = x2.b();
        } else {
            h0VarB = h0Var;
        }
        WeakHashMap weakHashMap2 = J.f401a;
        WindowInsets windowInsetsF = h0VarB.f();
        if (windowInsetsF == null) {
            return h0VarB;
        }
        WindowInsets windowInsetsB = AbstractC0033z.b(view, windowInsetsF);
        return !windowInsetsB.equals(windowInsetsF) ? h0.g(view, windowInsetsB) : h0VarB;
    }

    @Override // p011i.x
    public boolean l(m mVar) {
        Window.Callback callback;
        switch (this.f2168a) {
            case 2:
                Window.Callback callback2 = this.b.f2228l.getCallback();
                if (callback2 != null) {
                    callback2.onMenuOpened(108, mVar);
                }
                break;
            default:
                if (mVar == mVar.k()) {
                    z zVar = this.b;
                    if (zVar.F && (callback = zVar.f2228l.getCallback()) != null && !zVar.f2210Q) {
                        callback.onMenuOpened(108, mVar);
                        break;
                    }
                }
                break;
        }
        return true;
    }
}
