package p011i;

import I0.q;
import android.content.Context;
import android.content.res.Resources;
import android.graphics.Rect;
import android.os.Build;
import android.os.Handler;
import android.util.Log;
import android.view.Gravity;
import android.view.KeyEvent;
import android.view.LayoutInflater;
import android.view.MenuItem;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewTreeObserver;
import android.widget.FrameLayout;
import android.widget.HeaderViewListAdapter;
import android.widget.ListAdapter;
import android.widget.PopupWindow;
import android.widget.TextView;
import com.fortid.cryptowallet.R;
import java.lang.reflect.Method;
import java.util.ArrayList;
import java.util.Iterator;
import p013j.B;
import p013j.C0148s0;
import p013j.H0;
import p013j.I0;
import p013j.K0;

/* JADX INFO: loaded from: classes.dex */
public final class g extends u implements View.OnKeyListener, PopupWindow.OnDismissListener {
    public final Context b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f2477c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final int f2478d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final boolean f2479e;
    public final Handler f;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public View f2486n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public View f2487o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f2488p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f2489q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public boolean f2490r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public int f2491s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public int f2492t;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public boolean f2494v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public x f2495w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public ViewTreeObserver f2496x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public v f2497y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public boolean f2498z;
    public final ArrayList g = new ArrayList();

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final ArrayList f2480h = new ArrayList();

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final ViewTreeObserverOnGlobalLayoutListenerC0110d f2481i = new ViewTreeObserverOnGlobalLayoutListenerC0110d(0, this);

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final q f2482j = new q(2, this);

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final C.g f2483k = new C.g(24, this);

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f2484l = 0;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f2485m = 0;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public boolean f2493u = false;

    public g(Context context, View view, int i2, boolean z2) {
        this.b = context;
        this.f2486n = view;
        this.f2478d = i2;
        this.f2479e = z2;
        this.f2488p = view.getLayoutDirection() != 1 ? 1 : 0;
        Resources resources = context.getResources();
        this.f2477c = Math.max(resources.getDisplayMetrics().widthPixels / 2, resources.getDimensionPixelSize(R.dimen.abc_config_prefDialogWidth));
        this.f = new Handler();
    }

    @Override // p011i.y
    public final void a(m mVar, boolean z2) {
        ArrayList arrayList = this.f2480h;
        int size = arrayList.size();
        int i2 = 0;
        while (true) {
            if (i2 >= size) {
                i2 = -1;
                break;
            } else if (mVar == ((f) arrayList.get(i2)).b) {
                break;
            } else {
                i2++;
            }
        }
        if (i2 < 0) {
            return;
        }
        int i3 = i2 + 1;
        if (i3 < arrayList.size()) {
            ((f) arrayList.get(i3)).b.c(false);
        }
        f fVar = (f) arrayList.remove(i2);
        fVar.b.r(this);
        boolean z3 = this.f2498z;
        K0 k2 = fVar.f2475a;
        if (z3) {
            H0.b(k2.f2621z, null);
            k2.f2621z.setAnimationStyle(0);
        }
        k2.dismiss();
        int size2 = arrayList.size();
        if (size2 > 0) {
            this.f2488p = ((f) arrayList.get(size2 - 1)).f2476c;
        } else {
            this.f2488p = this.f2486n.getLayoutDirection() == 1 ? 0 : 1;
        }
        if (size2 != 0) {
            if (z2) {
                ((f) arrayList.get(0)).b.c(false);
                return;
            }
            return;
        }
        dismiss();
        x xVar = this.f2495w;
        if (xVar != null) {
            xVar.a(mVar, true);
        }
        ViewTreeObserver viewTreeObserver = this.f2496x;
        if (viewTreeObserver != null) {
            if (viewTreeObserver.isAlive()) {
                this.f2496x.removeGlobalOnLayoutListener(this.f2481i);
            }
            this.f2496x = null;
        }
        this.f2487o.removeOnAttachStateChangeListener(this.f2482j);
        this.f2497y.onDismiss();
    }

    @Override // p011i.C
    public final boolean b() {
        ArrayList arrayList = this.f2480h;
        return arrayList.size() > 0 && ((f) arrayList.get(0)).f2475a.f2621z.isShowing();
    }

    @Override // p011i.y
    public final void c() {
        Iterator it = this.f2480h.iterator();
        while (it.hasNext()) {
            ListAdapter adapter = ((f) it.next()).f2475a.f2600c.getAdapter();
            if (adapter instanceof HeaderViewListAdapter) {
                adapter = ((HeaderViewListAdapter) adapter).getWrappedAdapter();
            }
            ((j) adapter).notifyDataSetChanged();
        }
    }

    @Override // p011i.C
    public final void dismiss() {
        ArrayList arrayList = this.f2480h;
        int size = arrayList.size();
        if (size > 0) {
            f[] fVarArr = (f[]) arrayList.toArray(new f[size]);
            for (int i2 = size - 1; i2 >= 0; i2--) {
                f fVar = fVarArr[i2];
                if (fVar.f2475a.f2621z.isShowing()) {
                    fVar.f2475a.dismiss();
                }
            }
        }
    }

    @Override // p011i.C
    public final C0148s0 e() {
        ArrayList arrayList = this.f2480h;
        if (arrayList.isEmpty()) {
            return null;
        }
        return ((f) arrayList.get(arrayList.size() - 1)).f2475a.f2600c;
    }

    @Override // p011i.y
    public final boolean f() {
        return false;
    }

    @Override // p011i.C
    public final void h() {
        if (b()) {
            return;
        }
        ArrayList arrayList = this.g;
        Iterator it = arrayList.iterator();
        while (it.hasNext()) {
            v((m) it.next());
        }
        arrayList.clear();
        View view = this.f2486n;
        this.f2487o = view;
        if (view != null) {
            boolean z2 = this.f2496x == null;
            ViewTreeObserver viewTreeObserver = view.getViewTreeObserver();
            this.f2496x = viewTreeObserver;
            if (z2) {
                viewTreeObserver.addOnGlobalLayoutListener(this.f2481i);
            }
            this.f2487o.addOnAttachStateChangeListener(this.f2482j);
        }
    }

    @Override // p011i.y
    public final void i(x xVar) {
        this.f2495w = xVar;
    }

    @Override // p011i.y
    public final boolean k(E e2) {
        for (f fVar : this.f2480h) {
            if (e2 == fVar.b) {
                fVar.f2475a.f2600c.requestFocus();
                return true;
            }
        }
        if (!e2.hasVisibleItems()) {
            return false;
        }
        l(e2);
        x xVar = this.f2495w;
        if (xVar != null) {
            xVar.l(e2);
        }
        return true;
    }

    @Override // p011i.u
    public final void l(m mVar) {
        mVar.b(this, this.b);
        if (b()) {
            v(mVar);
        } else {
            this.g.add(mVar);
        }
    }

    @Override // p011i.u
    public final void n(View view) {
        if (this.f2486n != view) {
            this.f2486n = view;
            this.f2485m = Gravity.getAbsoluteGravity(this.f2484l, view.getLayoutDirection());
        }
    }

    @Override // p011i.u
    public final void o(boolean z2) {
        this.f2493u = z2;
    }

    @Override // android.widget.PopupWindow.OnDismissListener
    public final void onDismiss() {
        f fVar;
        ArrayList arrayList = this.f2480h;
        int size = arrayList.size();
        int i2 = 0;
        while (true) {
            if (i2 >= size) {
                fVar = null;
                break;
            }
            fVar = (f) arrayList.get(i2);
            if (!fVar.f2475a.f2621z.isShowing()) {
                break;
            } else {
                i2++;
            }
        }
        if (fVar != null) {
            fVar.b.c(false);
        }
    }

    @Override // android.view.View.OnKeyListener
    public final boolean onKey(View view, int i2, KeyEvent keyEvent) {
        if (keyEvent.getAction() != 1 || i2 != 82) {
            return false;
        }
        dismiss();
        return true;
    }

    @Override // p011i.u
    public final void p(int i2) {
        if (this.f2484l != i2) {
            this.f2484l = i2;
            this.f2485m = Gravity.getAbsoluteGravity(i2, this.f2486n.getLayoutDirection());
        }
    }

    @Override // p011i.u
    public final void q(int i2) {
        this.f2489q = true;
        this.f2491s = i2;
    }

    @Override // p011i.u
    public final void r(PopupWindow.OnDismissListener onDismissListener) {
        this.f2497y = (v) onDismissListener;
    }

    @Override // p011i.u
    public final void s(boolean z2) {
        this.f2494v = z2;
    }

    @Override // p011i.u
    public final void t(int i2) {
        this.f2490r = true;
        this.f2492t = i2;
    }

    /* JADX WARN: Code duplicated, block: B:46:0x00e9  */
    /* JADX WARN: Code duplicated, block: B:48:0x00f1  */
    /* JADX WARN: Code duplicated, block: B:53:0x0107  */
    /* JADX WARN: Code duplicated, block: B:56:0x0135  */
    /* JADX WARN: Code duplicated, block: B:58:0x0141  */
    /* JADX WARN: Code duplicated, block: B:59:0x0144  */
    /* JADX WARN: Code duplicated, block: B:60:0x0147  */
    /* JADX WARN: Code duplicated, block: B:64:0x014f  */
    /* JADX WARN: Code duplicated, block: B:65:0x0151  */
    /* JADX WARN: Code duplicated, block: B:68:0x015c A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:70:0x015f  */
    /* JADX WARN: Code duplicated, block: B:71:0x0166 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:72:0x0168  */
    /* JADX WARN: Code duplicated, block: B:73:0x016d  */
    /* JADX WARN: Code duplicated, block: B:75:0x017a  */
    /* JADX WARN: Code duplicated, block: B:77:0x017e  */
    /* JADX WARN: Code duplicated, block: B:80:0x0186  */
    /* JADX WARN: Code duplicated, block: B:83:0x018f  */
    /* JADX WARN: Code duplicated, block: B:84:0x0195  */
    /* JADX WARN: Code duplicated, block: B:94:0x00f5 A[EXC_TOP_SPLITTER, SYNTHETIC] */
    public final void v(m mVar) {
        f fVar;
        View childAt;
        Rect rect;
        Rect rect2;
        int i2;
        B b;
        C0148s0 c0148s0;
        int[] iArr;
        Rect rect3;
        int i3;
        int i4;
        boolean z2;
        Method method;
        MenuItem item;
        j jVar;
        int headersCount;
        int firstVisiblePosition;
        Context context = this.b;
        LayoutInflater layoutInflaterFrom = LayoutInflater.from(context);
        j jVar2 = new j(mVar, layoutInflaterFrom, this.f2479e, R.layout.abc_cascading_menu_item_layout);
        if (!b() && this.f2493u) {
            jVar2.f2505c = true;
        } else if (b()) {
            jVar2.f2505c = u.u(mVar);
        }
        int iM = u.m(jVar2, context, this.f2477c);
        K0 k2 = new K0(context, null, this.f2478d);
        k2.f2637C = this.f2483k;
        k2.f2611p = this;
        k2.f2621z.setOnDismissListener(this);
        k2.f2610o = this.f2486n;
        k2.f2607l = this.f2485m;
        k2.f2620y = true;
        k2.f2621z.setFocusable(true);
        k2.f2621z.setInputMethodMode(2);
        k2.n(jVar2);
        k2.r(iM);
        k2.f2607l = this.f2485m;
        ArrayList arrayList = this.f2480h;
        if (arrayList.size() > 0) {
            fVar = (f) arrayList.get(arrayList.size() - 1);
            m mVar2 = fVar.b;
            int size = mVar2.f.size();
            int i5 = 0;
            while (true) {
                if (i5 >= size) {
                    item = null;
                    break;
                }
                item = mVar2.getItem(i5);
                if (item.hasSubMenu() && mVar == item.getSubMenu()) {
                    break;
                } else {
                    i5++;
                }
            }
            if (item == null) {
                childAt = null;
            } else {
                C0148s0 c0148s1 = fVar.f2475a.f2600c;
                ListAdapter adapter = c0148s1.getAdapter();
                if (adapter instanceof HeaderViewListAdapter) {
                    HeaderViewListAdapter headerViewListAdapter = (HeaderViewListAdapter) adapter;
                    headersCount = headerViewListAdapter.getHeadersCount();
                    jVar = (j) headerViewListAdapter.getWrappedAdapter();
                } else {
                    jVar = (j) adapter;
                    headersCount = 0;
                }
                int count = jVar.getCount();
                int i6 = 0;
                while (true) {
                    if (i6 >= count) {
                        i6 = -1;
                        break;
                    } else if (item == jVar.getItem(i6)) {
                        break;
                    } else {
                        i6++;
                    }
                }
                if (i6 != -1 && (firstVisiblePosition = (i6 + headersCount) - c0148s1.getFirstVisiblePosition()) >= 0 && firstVisiblePosition < c0148s1.getChildCount()) {
                    childAt = c0148s1.getChildAt(firstVisiblePosition);
                }
            }
            if (childAt != null) {
                i2 = Build.VERSION.SDK_INT;
                b = k2.f2621z;
                if (i2 <= 28) {
                    method = K0.f2636D;
                    if (method != null) {
                        try {
                            method.invoke(b, Boolean.FALSE);
                        } catch (Exception unused) {
                            Log.i("MenuPopupWindow", "Could not invoke setTouchModal() on PopupWindow. Oh well.");
                        }
                    }
                } else {
                    I0.a(b, false);
                }
                H0.a(k2.f2621z, null);
                c0148s0 = ((f) arrayList.get(arrayList.size() - 1)).f2475a.f2600c;
                iArr = new int[2];
                c0148s0.getLocationOnScreen(iArr);
                rect3 = new Rect();
                this.f2487o.getWindowVisibleDisplayFrame(rect3);
                if (this.f2488p == 1) {
                    if (c0148s0.getWidth() + iArr[0] + iM > rect3.right) {
                        i4 = 0;
                        i3 = 1;
                    } else {
                        i3 = 1;
                        i4 = 1;
                    }
                } else if (iArr[0] - iM < 0) {
                    i3 = 1;
                    i4 = 1;
                } else {
                    i4 = 0;
                    i3 = 1;
                }
                if (i4 == i3) {
                    z2 = true;
                } else {
                    z2 = false;
                }
                this.f2488p = i4;
                k2.f2610o = childAt;
                if ((this.f2485m & 5) == 5) {
                    if (!z2) {
                        iM = 0 - childAt.getWidth();
                    }
                } else if (z2) {
                    iM = childAt.getWidth();
                } else {
                    iM = 0 - iM;
                }
                k2.f = iM;
                k2.f2606k = true;
                k2.f2605j = true;
                k2.l(0);
            } else {
                if (this.f2489q) {
                    k2.f = this.f2491s;
                }
                if (this.f2490r) {
                    k2.l(this.f2492t);
                }
                rect = this.f2565a;
                if (rect != null) {
                    rect2 = new Rect(rect);
                } else {
                    rect2 = null;
                }
                k2.f2619x = rect2;
            }
            arrayList.add(new f(k2, mVar, this.f2488p));
            k2.h();
            C0148s0 c0148s2 = k2.f2600c;
            c0148s2.setOnKeyListener(this);
            if (fVar == null || !this.f2494v || mVar.f2518m == null) {
                return;
            }
            FrameLayout frameLayout = (FrameLayout) layoutInflaterFrom.inflate(R.layout.abc_popup_menu_header_item_layout, (ViewGroup) c0148s2, false);
            TextView textView = (TextView) frameLayout.findViewById(android.R.id.title);
            frameLayout.setEnabled(false);
            textView.setText(mVar.f2518m);
            c0148s2.addHeaderView(frameLayout, null, false);
            k2.h();
            return;
        }
        fVar = null;
        childAt = null;
        if (childAt != null) {
            i2 = Build.VERSION.SDK_INT;
            b = k2.f2621z;
            if (i2 <= 28) {
                method = K0.f2636D;
                if (method != null) {
                    method.invoke(b, Boolean.FALSE);
                }
            } else {
                I0.a(b, false);
            }
            H0.a(k2.f2621z, null);
            c0148s0 = ((f) arrayList.get(arrayList.size() - 1)).f2475a.f2600c;
            iArr = new int[2];
            c0148s0.getLocationOnScreen(iArr);
            rect3 = new Rect();
            this.f2487o.getWindowVisibleDisplayFrame(rect3);
            if (this.f2488p == 1) {
                if (c0148s0.getWidth() + iArr[0] + iM > rect3.right) {
                    i4 = 0;
                    i3 = 1;
                } else {
                    i3 = 1;
                    i4 = 1;
                }
            } else if (iArr[0] - iM < 0) {
                i3 = 1;
                i4 = 1;
            } else {
                i4 = 0;
                i3 = 1;
            }
            if (i4 == i3) {
                z2 = true;
            } else {
                z2 = false;
            }
            this.f2488p = i4;
            k2.f2610o = childAt;
            if ((this.f2485m & 5) == 5) {
                if (!z2) {
                    iM = 0 - childAt.getWidth();
                }
            } else if (z2) {
                iM = childAt.getWidth();
            } else {
                iM = 0 - iM;
            }
            k2.f = iM;
            k2.f2606k = true;
            k2.f2605j = true;
            k2.l(0);
        } else {
            if (this.f2489q) {
                k2.f = this.f2491s;
            }
            if (this.f2490r) {
                k2.l(this.f2492t);
            }
            rect = this.f2565a;
            if (rect != null) {
                rect2 = new Rect(rect);
            } else {
                rect2 = null;
            }
            k2.f2619x = rect2;
        }
        arrayList.add(new f(k2, mVar, this.f2488p));
        k2.h();
        C0148s0 c0148s3 = k2.f2600c;
        c0148s3.setOnKeyListener(this);
        if (fVar == null) {
        }
    }
}
