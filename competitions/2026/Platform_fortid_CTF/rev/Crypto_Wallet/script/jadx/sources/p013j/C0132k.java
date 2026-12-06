package p013j;

import C.g;
import android.content.Context;
import android.content.res.Configuration;
import android.content.res.Resources;
import android.graphics.drawable.Drawable;
import android.util.SparseBooleanArray;
import android.view.LayoutInflater;
import android.view.MenuItem;
import android.view.View;
import android.view.ViewGroup;
import androidx.appcompat.view.menu.ActionMenuItemView;
import androidx.appcompat.widget.ActionMenuView;
import com.fortid.cryptowallet.R;
import java.util.ArrayList;
import p011i.A;
import p011i.E;
import p011i.m;
import p011i.o;
import p011i.p;
import p011i.u;
import p011i.x;
import p011i.y;
import p011i.z;

/* JADX INFO: renamed from: j.k, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0132k implements y {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Context f2735a;
    public Context b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public m f2736c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final LayoutInflater f2737d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public x f2738e;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public A f2739h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public C0130j f2740i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public Drawable f2741j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f2742k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public boolean f2743l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public boolean f2744m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public int f2745n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public int f2746o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f2747p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f2748q;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public C0124g f2750s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public C0124g f2751t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public RunnableC0128i f2752u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public C0126h f2753v;
    public final int f = R.layout.abc_action_menu_layout;
    public final int g = R.layout.abc_action_menu_item_layout;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final SparseBooleanArray f2749r = new SparseBooleanArray();

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public final g f2754w = new g(26, this);

    public C0132k(Context context) {
        this.f2735a = context;
        this.f2737d = LayoutInflater.from(context);
    }

    @Override // p011i.y
    public final void a(m mVar, boolean z2) {
        e();
        C0124g c0124g = this.f2751t;
        if (c0124g != null && c0124g.b()) {
            c0124g.f2572i.dismiss();
        }
        x xVar = this.f2738e;
        if (xVar != null) {
            xVar.a(mVar, z2);
        }
    }

    /* JADX WARN: Multi-variable type inference failed */
    public final View b(o oVar, View view, ViewGroup viewGroup) {
        z zVar;
        View actionView = oVar.getActionView();
        if (actionView == null || oVar.e()) {
            if (view instanceof z) {
                zVar = (z) view;
            } else {
                zVar = (z) this.f2737d.inflate(this.g, viewGroup, false);
            }
            zVar.c(oVar);
            ActionMenuItemView actionMenuItemView = (ActionMenuItemView) zVar;
            actionMenuItemView.setItemInvoker((ActionMenuView) this.f2739h);
            if (this.f2753v == null) {
                this.f2753v = new C0126h(this);
            }
            actionMenuItemView.setPopupCallback(this.f2753v);
            actionView = (View) zVar;
        }
        actionView.setVisibility(oVar.f2534C ? 8 : 0);
        ViewGroup.LayoutParams layoutParams = actionView.getLayoutParams();
        ((ActionMenuView) viewGroup).getClass();
        if (!(layoutParams instanceof C0136m)) {
            actionView.setLayoutParams(ActionMenuView.k(layoutParams));
        }
        return actionView;
    }

    /* JADX WARN: Multi-variable type inference failed */
    @Override // p011i.y
    public final void c() {
        int i2;
        ViewGroup viewGroup = (ViewGroup) this.f2739h;
        ArrayList arrayList = null;
        boolean z2 = false;
        if (viewGroup != null) {
            m mVar = this.f2736c;
            if (mVar != null) {
                mVar.i();
                ArrayList arrayListL = this.f2736c.l();
                int size = arrayListL.size();
                i2 = 0;
                for (int i3 = 0; i3 < size; i3++) {
                    o oVar = (o) arrayListL.get(i3);
                    if (oVar.f()) {
                        View childAt = viewGroup.getChildAt(i2);
                        o itemData = childAt instanceof z ? ((z) childAt).getItemData() : null;
                        View viewB = b(oVar, childAt, viewGroup);
                        if (oVar != itemData) {
                            viewB.setPressed(false);
                            viewB.jumpDrawablesToCurrentState();
                        }
                        if (viewB != childAt) {
                            ViewGroup viewGroup2 = (ViewGroup) viewB.getParent();
                            if (viewGroup2 != null) {
                                viewGroup2.removeView(viewB);
                            }
                            ((ViewGroup) this.f2739h).addView(viewB, i2);
                        }
                        i2++;
                    }
                }
            } else {
                i2 = 0;
            }
            while (i2 < viewGroup.getChildCount()) {
                if (viewGroup.getChildAt(i2) == this.f2740i) {
                    i2++;
                } else {
                    viewGroup.removeViewAt(i2);
                }
            }
        }
        ((View) this.f2739h).requestLayout();
        m mVar2 = this.f2736c;
        if (mVar2 != null) {
            mVar2.i();
            ArrayList arrayList2 = mVar2.f2514i;
            int size2 = arrayList2.size();
            for (int i4 = 0; i4 < size2; i4++) {
                p pVar = ((o) arrayList2.get(i4)).f2532A;
            }
        }
        m mVar3 = this.f2736c;
        if (mVar3 != null) {
            mVar3.i();
            arrayList = mVar3.f2515j;
        }
        if (this.f2743l && arrayList != null) {
            int size3 = arrayList.size();
            if (size3 == 1) {
                z2 = !((o) arrayList.get(0)).f2534C;
            } else if (size3 > 0) {
                z2 = true;
            }
        }
        if (z2) {
            if (this.f2740i == null) {
                this.f2740i = new C0130j(this, this.f2735a);
            }
            ViewGroup viewGroup3 = (ViewGroup) this.f2740i.getParent();
            if (viewGroup3 != this.f2739h) {
                if (viewGroup3 != null) {
                    viewGroup3.removeView(this.f2740i);
                }
                ActionMenuView actionMenuView = (ActionMenuView) this.f2739h;
                C0130j c0130j = this.f2740i;
                actionMenuView.getClass();
                C0136m c0136mJ = ActionMenuView.j();
                c0136mJ.f2755a = true;
                actionMenuView.addView(c0130j, c0136mJ);
            }
        } else {
            C0130j c0130j2 = this.f2740i;
            if (c0130j2 != null) {
                Object parent = c0130j2.getParent();
                Object obj = this.f2739h;
                if (parent == obj) {
                    ((ViewGroup) obj).removeView(this.f2740i);
                }
            }
        }
        ((ActionMenuView) this.f2739h).setOverflowReserved(this.f2743l);
    }

    @Override // p011i.y
    public final boolean d(o oVar) {
        return false;
    }

    public final boolean e() {
        Object obj;
        RunnableC0128i runnableC0128i = this.f2752u;
        if (runnableC0128i != null && (obj = this.f2739h) != null) {
            ((View) obj).removeCallbacks(runnableC0128i);
            this.f2752u = null;
            return true;
        }
        C0124g c0124g = this.f2750s;
        if (c0124g == null) {
            return false;
        }
        if (c0124g.b()) {
            c0124g.f2572i.dismiss();
        }
        return true;
    }

    @Override // p011i.y
    public final boolean f() {
        int size;
        ArrayList arrayListL;
        int i2;
        boolean z2;
        m mVar = this.f2736c;
        if (mVar != null) {
            arrayListL = mVar.l();
            size = arrayListL.size();
        } else {
            size = 0;
            arrayListL = null;
        }
        int i3 = this.f2747p;
        int i4 = this.f2746o;
        int iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(0, 0);
        ViewGroup viewGroup = (ViewGroup) this.f2739h;
        int i5 = 0;
        boolean z3 = false;
        int i6 = 0;
        int i7 = 0;
        while (true) {
            i2 = 2;
            z2 = true;
            if (i5 >= size) {
                break;
            }
            o oVar = (o) arrayListL.get(i5);
            int i8 = oVar.f2556y;
            if ((i8 & 2) == 2) {
                i6++;
            } else if ((i8 & 1) == 1) {
                i7++;
            } else {
                z3 = true;
            }
            if (this.f2748q && oVar.f2534C) {
                i3 = 0;
            }
            i5++;
        }
        if (this.f2743l && (z3 || i7 + i6 > i3)) {
            i3--;
        }
        int i9 = i3 - i6;
        SparseBooleanArray sparseBooleanArray = this.f2749r;
        sparseBooleanArray.clear();
        int i10 = 0;
        int i11 = 0;
        while (i10 < size) {
            o oVar2 = (o) arrayListL.get(i10);
            int i12 = oVar2.f2556y;
            boolean z4 = (i12 & 2) == i2 ? z2 : false;
            int i13 = oVar2.b;
            if (z4) {
                View viewB = b(oVar2, null, viewGroup);
                viewB.measure(iMakeMeasureSpec, iMakeMeasureSpec);
                int measuredWidth = viewB.getMeasuredWidth();
                i4 -= measuredWidth;
                if (i11 == 0) {
                    i11 = measuredWidth;
                }
                if (i13 != 0) {
                    sparseBooleanArray.put(i13, z2);
                }
                oVar2.g(z2);
            } else {
                if ((i12 & 1) == z2) {
                    boolean z5 = sparseBooleanArray.get(i13);
                    boolean z6 = ((i9 > 0 || z5) && i4 > 0) ? z2 : false;
                    if (z6) {
                        View viewB2 = b(oVar2, null, viewGroup);
                        viewB2.measure(iMakeMeasureSpec, iMakeMeasureSpec);
                        int measuredWidth2 = viewB2.getMeasuredWidth();
                        i4 -= measuredWidth2;
                        if (i11 == 0) {
                            i11 = measuredWidth2;
                        }
                        z6 &= i4 + i11 > 0;
                    }
                    if (z6 && i13 != 0) {
                        sparseBooleanArray.put(i13, true);
                    } else if (z5) {
                        sparseBooleanArray.put(i13, false);
                        for (int i14 = 0; i14 < i10; i14++) {
                            o oVar3 = (o) arrayListL.get(i14);
                            if (oVar3.b == i13) {
                                if (oVar3.f()) {
                                    i9++;
                                }
                                oVar3.g(false);
                            }
                        }
                    }
                    if (z6) {
                        i9--;
                    }
                    oVar2.g(z6);
                } else {
                    oVar2.g(false);
                }
                i10++;
                i2 = 2;
                z2 = true;
            }
            i10++;
            i2 = 2;
            z2 = true;
        }
        return z2;
    }

    @Override // p011i.y
    public final void g(Context context, m mVar) {
        this.b = context;
        LayoutInflater.from(context);
        this.f2736c = mVar;
        Resources resources = context.getResources();
        if (!this.f2744m) {
            this.f2743l = true;
        }
        int i2 = 2;
        this.f2745n = context.getResources().getDisplayMetrics().widthPixels / 2;
        Configuration configuration = context.getResources().getConfiguration();
        int i3 = configuration.screenWidthDp;
        int i4 = configuration.screenHeightDp;
        if (configuration.smallestScreenWidthDp > 600 || i3 > 600 || ((i3 > 960 && i4 > 720) || (i3 > 720 && i4 > 960))) {
            i2 = 5;
        } else if (i3 >= 500 || ((i3 > 640 && i4 > 480) || (i3 > 480 && i4 > 640))) {
            i2 = 4;
        } else if (i3 >= 360) {
            i2 = 3;
        }
        this.f2747p = i2;
        int measuredWidth = this.f2745n;
        if (this.f2743l) {
            if (this.f2740i == null) {
                C0130j c0130j = new C0130j(this, this.f2735a);
                this.f2740i = c0130j;
                if (this.f2742k) {
                    c0130j.setImageDrawable(this.f2741j);
                    this.f2741j = null;
                    this.f2742k = false;
                }
                int iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(0, 0);
                this.f2740i.measure(iMakeMeasureSpec, iMakeMeasureSpec);
            }
            measuredWidth -= this.f2740i.getMeasuredWidth();
        } else {
            this.f2740i = null;
        }
        this.f2746o = measuredWidth;
        float f = resources.getDisplayMetrics().density;
    }

    public final boolean h() {
        C0124g c0124g = this.f2750s;
        return c0124g != null && c0124g.b();
    }

    @Override // p011i.y
    public final void i(x xVar) {
        throw null;
    }

    @Override // p011i.y
    public final boolean j(o oVar) {
        return false;
    }

    /* JADX WARN: Multi-variable type inference failed */
    @Override // p011i.y
    public final boolean k(E e2) {
        boolean z2;
        if (!e2.hasVisibleItems()) {
            return false;
        }
        E e3 = e2;
        while (true) {
            m mVar = e3.f2455z;
            if (mVar == this.f2736c) {
                break;
            }
            e3 = (E) mVar;
        }
        ViewGroup viewGroup = (ViewGroup) this.f2739h;
        View view = null;
        view = null;
        if (viewGroup != null) {
            int childCount = viewGroup.getChildCount();
            for (int i2 = 0; i2 < childCount; i2++) {
                View childAt = viewGroup.getChildAt(i2);
                if ((childAt instanceof z) && ((z) childAt).getItemData() == e3.f2454A) {
                    view = childAt;
                    break;
                }
            }
        }
        if (view == null) {
            return false;
        }
        e2.f2454A.getClass();
        int size = e2.f.size();
        int i3 = 0;
        while (true) {
            if (i3 >= size) {
                z2 = false;
                break;
            }
            MenuItem item = e2.getItem(i3);
            if (item.isVisible() && item.getIcon() != null) {
                z2 = true;
                break;
            }
            i3++;
        }
        C0124g c0124g = new C0124g(this, this.b, e2, view);
        this.f2751t = c0124g;
        c0124g.g = z2;
        u uVar = c0124g.f2572i;
        if (uVar != null) {
            uVar.o(z2);
        }
        C0124g c0124g2 = this.f2751t;
        if (!c0124g2.b()) {
            if (c0124g2.f2570e == null) {
                throw new IllegalStateException("MenuPopupHelper cannot be used without an anchor");
            }
            c0124g2.d(0, 0, false, false);
        }
        x xVar = this.f2738e;
        if (xVar != null) {
            xVar.l(e2);
        }
        return true;
    }

    public final boolean l() {
        m mVar;
        if (!this.f2743l || h() || (mVar = this.f2736c) == null || this.f2739h == null || this.f2752u != null) {
            return false;
        }
        mVar.i();
        if (mVar.f2515j.isEmpty()) {
            return false;
        }
        RunnableC0128i runnableC0128i = new RunnableC0128i(this, new C0124g(this, this.b, this.f2736c, this.f2740i));
        this.f2752u = runnableC0128i;
        ((View) this.f2739h).post(runnableC0128i);
        return true;
    }
}
