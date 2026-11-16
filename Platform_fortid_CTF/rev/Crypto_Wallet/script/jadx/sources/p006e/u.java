package p006e;

import B.i;
import H0.n;
import K.AbstractC0033z;
import K.J;
import K.K;
import android.content.Context;
import android.content.res.Resources;
import android.util.AttributeSet;
import android.util.TypedValue;
import android.view.ActionMode;
import android.view.KeyCharacterMap;
import android.view.KeyEvent;
import android.view.LayoutInflater;
import android.view.Menu;
import android.view.MenuItem;
import android.view.MotionEvent;
import android.view.SearchEvent;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowManager;
import android.view.accessibility.AccessibilityEvent;
import android.widget.PopupWindow;
import androidx.appcompat.widget.ActionBarContextView;
import androidx.appcompat.widget.ViewStubCompat;
import com.fortid.cryptowallet.R;
import java.util.ArrayList;
import java.util.List;
import java.util.WeakHashMap;
import p009h.a;
import p009h.c;
import p009h.d;
import p009h.k;
import p009h.l;
import p011i.m;
import p023o.j;

/* JADX INFO: loaded from: classes.dex */
public final class u implements Window.Callback {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Window.Callback f2170a;
    public boolean b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f2171c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f2172d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ z f2173e;

    public u(z zVar, Window.Callback callback) {
        this.f2173e = zVar;
        if (callback == null) {
            throw new IllegalArgumentException("Window callback may not be null");
        }
        this.f2170a = callback;
    }

    public final void a(Window.Callback callback) {
        try {
            this.b = true;
            callback.onContentChanged();
        } finally {
            this.b = false;
        }
    }

    public final boolean b(int i2, Menu menu) {
        return this.f2170a.onMenuOpened(i2, menu);
    }

    public final void c(int i2, Menu menu) {
        this.f2170a.onPanelClosed(i2, menu);
    }

    public final void d(List list, Menu menu, int i2) {
        l.a(this.f2170a, list, menu, i2);
    }

    @Override // android.view.Window.Callback
    public final boolean dispatchGenericMotionEvent(MotionEvent motionEvent) {
        return this.f2170a.dispatchGenericMotionEvent(motionEvent);
    }

    @Override // android.view.Window.Callback
    public final boolean dispatchKeyEvent(KeyEvent keyEvent) {
        boolean z2 = this.f2171c;
        Window.Callback callback = this.f2170a;
        if (z2) {
            return callback.dispatchKeyEvent(keyEvent);
        }
        return this.f2173e.t(keyEvent) || callback.dispatchKeyEvent(keyEvent);
    }

    /* JADX WARN: Code duplicated, block: B:17:0x003b  */
    /* JADX WARN: Code duplicated, block: B:18:0x003d  */
    /* JADX WARN: Code duplicated, block: B:25:0x0052  */
    /* JADX WARN: Code duplicated, block: B:27:0x0056  */
    @Override // android.view.Window.Callback
    public final boolean dispatchKeyShortcutEvent(KeyEvent keyEvent) {
        y yVar;
        boolean z2;
        boolean zE;
        m mVar;
        boolean zPerformShortcut;
        if (this.f2170a.dispatchKeyShortcutEvent(keyEvent)) {
            return true;
        }
        int keyCode = keyEvent.getKeyCode();
        z zVar = this.f2173e;
        zVar.z();
        J j2 = zVar.f2231o;
        if (j2 == null) {
            yVar = zVar.f2206M;
            if (yVar == null && zVar.E(yVar, keyEvent.getKeyCode(), keyEvent)) {
                y yVar2 = zVar.f2206M;
                if (yVar2 != null) {
                    yVar2.f2187l = true;
                }
            } else {
                if (zVar.f2206M == null) {
                    y yVarY = zVar.y(0);
                    zVar.F(yVarY, keyEvent);
                    zE = zVar.E(yVarY, keyEvent.getKeyCode(), keyEvent);
                    yVarY.f2186k = false;
                    if (zE) {
                    }
                }
                z2 = false;
            }
            z2 = true;
        } else {
            I i2 = j2.f2108o;
            if (i2 == null || (mVar = i2.f2094d) == null) {
                zPerformShortcut = false;
            } else {
                mVar.setQwertyMode(KeyCharacterMap.load(keyEvent.getDeviceId()).getKeyboardType() != 1);
                zPerformShortcut = mVar.performShortcut(keyCode, keyEvent, 0);
            }
            if (zPerformShortcut) {
                z2 = true;
            } else {
                yVar = zVar.f2206M;
                if (yVar == null) {
                    if (zVar.f2206M == null) {
                        y yVarY2 = zVar.y(0);
                        zVar.F(yVarY2, keyEvent);
                        zE = zVar.E(yVarY2, keyEvent.getKeyCode(), keyEvent);
                        yVarY2.f2186k = false;
                        if (zE) {
                            z2 = true;
                        }
                    }
                    z2 = false;
                } else {
                    if (zVar.f2206M == null) {
                        y yVarY3 = zVar.y(0);
                        zVar.F(yVarY3, keyEvent);
                        zE = zVar.E(yVarY3, keyEvent.getKeyCode(), keyEvent);
                        yVarY3.f2186k = false;
                        if (zE) {
                            z2 = true;
                        }
                    }
                    z2 = false;
                }
            }
        }
        return z2;
    }

    @Override // android.view.Window.Callback
    public final boolean dispatchPopulateAccessibilityEvent(AccessibilityEvent accessibilityEvent) {
        return this.f2170a.dispatchPopulateAccessibilityEvent(accessibilityEvent);
    }

    @Override // android.view.Window.Callback
    public final boolean dispatchTouchEvent(MotionEvent motionEvent) {
        return this.f2170a.dispatchTouchEvent(motionEvent);
    }

    @Override // android.view.Window.Callback
    public final boolean dispatchTrackballEvent(MotionEvent motionEvent) {
        return this.f2170a.dispatchTrackballEvent(motionEvent);
    }

    @Override // android.view.Window.Callback
    public final void onActionModeFinished(ActionMode actionMode) {
        this.f2170a.onActionModeFinished(actionMode);
    }

    @Override // android.view.Window.Callback
    public final void onActionModeStarted(ActionMode actionMode) {
        this.f2170a.onActionModeStarted(actionMode);
    }

    @Override // android.view.Window.Callback
    public final void onAttachedToWindow() {
        this.f2170a.onAttachedToWindow();
    }

    @Override // android.view.Window.Callback
    public final void onContentChanged() {
        if (this.b) {
            this.f2170a.onContentChanged();
        }
    }

    @Override // android.view.Window.Callback
    public final boolean onCreatePanelMenu(int i2, Menu menu) {
        if (i2 != 0 || (menu instanceof m)) {
            return this.f2170a.onCreatePanelMenu(i2, menu);
        }
        return false;
    }

    @Override // android.view.Window.Callback
    public final View onCreatePanelView(int i2) {
        return this.f2170a.onCreatePanelView(i2);
    }

    @Override // android.view.Window.Callback
    public final void onDetachedFromWindow() {
        this.f2170a.onDetachedFromWindow();
    }

    @Override // android.view.Window.Callback
    public final boolean onMenuItemSelected(int i2, MenuItem menuItem) {
        return this.f2170a.onMenuItemSelected(i2, menuItem);
    }

    @Override // android.view.Window.Callback
    public final boolean onMenuOpened(int i2, Menu menu) {
        b(i2, menu);
        z zVar = this.f2173e;
        if (i2 == 108) {
            zVar.z();
            J j2 = zVar.f2231o;
            if (j2 != null && true != j2.f2111r) {
                j2.f2111r = true;
                ArrayList arrayList = j2.f2112s;
                if (arrayList.size() > 0) {
                    arrayList.get(0).getClass();
                    throw new ClassCastException();
                }
            }
        } else {
            zVar.getClass();
        }
        return true;
    }

    @Override // android.view.Window.Callback
    public final void onPanelClosed(int i2, Menu menu) {
        if (this.f2172d) {
            this.f2170a.onPanelClosed(i2, menu);
            return;
        }
        c(i2, menu);
        z zVar = this.f2173e;
        if (i2 != 108) {
            if (i2 != 0) {
                zVar.getClass();
                return;
            }
            y yVarY = zVar.y(i2);
            if (yVarY.f2188m) {
                zVar.r(yVarY, false);
                return;
            }
            return;
        }
        zVar.z();
        J j2 = zVar.f2231o;
        if (j2 == null || !j2.f2111r) {
            return;
        }
        j2.f2111r = false;
        ArrayList arrayList = j2.f2112s;
        if (arrayList.size() <= 0) {
            return;
        }
        arrayList.get(0).getClass();
        throw new ClassCastException();
    }

    @Override // android.view.Window.Callback
    public final void onPointerCaptureChanged(boolean z2) {
        p009h.m.a(this.f2170a, z2);
    }

    @Override // android.view.Window.Callback
    public final boolean onPreparePanel(int i2, View view, Menu menu) {
        m mVar = menu instanceof m ? (m) menu : null;
        if (i2 == 0 && mVar == null) {
            return false;
        }
        if (mVar != null) {
            mVar.f2529x = true;
        }
        boolean zOnPreparePanel = this.f2170a.onPreparePanel(i2, view, menu);
        if (mVar != null) {
            mVar.f2529x = false;
        }
        return zOnPreparePanel;
    }

    @Override // android.view.Window.Callback
    public final void onProvideKeyboardShortcuts(List list, Menu menu, int i2) {
        m mVar = this.f2173e.y(0).f2183h;
        if (mVar != null) {
            d(list, mVar, i2);
        } else {
            d(list, menu, i2);
        }
    }

    @Override // android.view.Window.Callback
    public final boolean onSearchRequested(SearchEvent searchEvent) {
        return k.a(this.f2170a, searchEvent);
    }

    @Override // android.view.Window.Callback
    public final void onWindowAttributesChanged(WindowManager.LayoutParams layoutParams) {
        this.f2170a.onWindowAttributesChanged(layoutParams);
    }

    @Override // android.view.Window.Callback
    public final void onWindowFocusChanged(boolean z2) {
        this.f2170a.onWindowFocusChanged(z2);
    }

    @Override // android.view.Window.Callback
    public final ActionMode onWindowStartingActionMode(ActionMode.Callback callback, int i2) {
        ViewGroup viewGroup;
        int i3 = 1;
        boolean z2 = false;
        z zVar = this.f2173e;
        zVar.getClass();
        if (i2 != 0) {
            return k.b(this.f2170a, callback, i2);
        }
        Context context = zVar.f2227k;
        n nVar = new n();
        nVar.b = context;
        nVar.f260a = callback;
        nVar.f261c = new ArrayList();
        nVar.f262d = new j(0);
        a aVar = zVar.f2237u;
        if (aVar != null) {
            aVar.a();
        }
        i iVar = new i(zVar, nVar, 14, z2);
        zVar.z();
        J j2 = zVar.f2231o;
        if (j2 != null) {
            I i4 = j2.f2108o;
            if (i4 != null) {
                i4.a();
            }
            j2.f2102i.setHideOnContentScrollEnabled(false);
            j2.f2105l.e();
            I i5 = new I(j2, j2.f2105l.getContext(), iVar);
            m mVar = i5.f2094d;
            mVar.w();
            try {
                boolean zO = ((n) i5.f2095e.b).o(i5, mVar);
                mVar.v();
                if (zO) {
                    j2.f2108o = i5;
                    i5.h();
                    j2.f2105l.c(i5);
                    j2.Z(true);
                } else {
                    i5 = null;
                }
                zVar.f2237u = i5;
            } catch (Throwable th) {
                mVar.v();
                throw th;
            }
        }
        if (zVar.f2237u == null) {
            K k2 = zVar.f2241y;
            if (k2 != null) {
                k2.b();
            }
            a aVar2 = zVar.f2237u;
            if (aVar2 != null) {
                aVar2.a();
            }
            if (zVar.f2238v == null) {
                boolean z3 = zVar.f2202I;
                Context context2 = zVar.f2227k;
                if (z3) {
                    TypedValue typedValue = new TypedValue();
                    Resources.Theme theme = context2.getTheme();
                    theme.resolveAttribute(R.attr.actionBarTheme, typedValue, true);
                    if (typedValue.resourceId != 0) {
                        Resources.Theme themeNewTheme = context2.getResources().newTheme();
                        themeNewTheme.setTo(theme);
                        themeNewTheme.applyStyle(typedValue.resourceId, true);
                        c cVar = new c(context2, 0);
                        cVar.getTheme().setTo(themeNewTheme);
                        context2 = cVar;
                    }
                    zVar.f2238v = new ActionBarContextView(context2, null);
                    PopupWindow popupWindow = new PopupWindow(context2, (AttributeSet) null, R.attr.actionModePopupWindowStyle);
                    zVar.f2239w = popupWindow;
                    popupWindow.setWindowLayoutType(2);
                    zVar.f2239w.setContentView(zVar.f2238v);
                    zVar.f2239w.setWidth(-1);
                    context2.getTheme().resolveAttribute(R.attr.actionBarSize, typedValue, true);
                    zVar.f2238v.setContentHeight(TypedValue.complexToDimensionPixelSize(typedValue.data, context2.getResources().getDisplayMetrics()));
                    zVar.f2239w.setHeight(-2);
                    zVar.f2240x = new o(zVar, i3);
                } else {
                    ViewStubCompat viewStubCompat = (ViewStubCompat) zVar.f2195A.findViewById(R.id.action_mode_bar_stub);
                    if (viewStubCompat != null) {
                        zVar.z();
                        J j3 = zVar.f2231o;
                        Context contextA0 = j3 != null ? j3.a0() : null;
                        if (contextA0 != null) {
                            context2 = contextA0;
                        }
                        viewStubCompat.setLayoutInflater(LayoutInflater.from(context2));
                        zVar.f2238v = (ActionBarContextView) viewStubCompat.a();
                    }
                }
            }
            if (zVar.f2238v != null) {
                K k3 = zVar.f2241y;
                if (k3 != null) {
                    k3.b();
                }
                zVar.f2238v.e();
                Context context3 = zVar.f2238v.getContext();
                ActionBarContextView actionBarContextView = zVar.f2238v;
                d dVar = new d();
                dVar.f2383c = context3;
                dVar.f2384d = actionBarContextView;
                dVar.f2385e = iVar;
                m mVar2 = new m(actionBarContextView.getContext());
                mVar2.f2517l = 1;
                dVar.f2386h = mVar2;
                mVar2.f2512e = dVar;
                if (((n) iVar.b).o(dVar, mVar2)) {
                    dVar.h();
                    zVar.f2238v.c(dVar);
                    zVar.f2237u = dVar;
                    if (zVar.f2242z && (viewGroup = zVar.f2195A) != null && viewGroup.isLaidOut()) {
                        zVar.f2238v.setAlpha(0.0f);
                        K kA = J.a(zVar.f2238v);
                        kA.a(1.0f);
                        zVar.f2241y = kA;
                        kA.d(new q(i3, zVar));
                    } else {
                        zVar.f2238v.setAlpha(1.0f);
                        zVar.f2238v.setVisibility(0);
                        if (zVar.f2238v.getParent() instanceof View) {
                            View view = (View) zVar.f2238v.getParent();
                            WeakHashMap weakHashMap = J.f401a;
                            AbstractC0033z.c(view);
                        }
                    }
                    if (zVar.f2239w != null) {
                        zVar.f2228l.getDecorView().post(zVar.f2240x);
                    }
                } else {
                    zVar.f2237u = null;
                }
            }
            zVar.H();
            zVar.f2237u = zVar.f2237u;
        }
        zVar.H();
        a aVar3 = zVar.f2237u;
        if (aVar3 != null) {
            return nVar.f(aVar3);
        }
        return null;
    }

    @Override // android.view.Window.Callback
    public final boolean onSearchRequested() {
        return this.f2170a.onSearchRequested();
    }

    @Override // android.view.Window.Callback
    public final ActionMode onWindowStartingActionMode(ActionMode.Callback callback) {
        return null;
    }
}
