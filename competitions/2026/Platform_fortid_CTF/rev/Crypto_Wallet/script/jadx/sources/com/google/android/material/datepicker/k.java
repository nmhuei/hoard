package com.google.android.material.datepicker;

import K.J;
import Z.B;
import Z.d0;
import android.R;
import android.content.res.Resources;
import android.os.Bundle;
import android.view.ContextThemeWrapper;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.view.animation.DecelerateInterpolator;
import android.widget.GridView;
import android.widget.ListAdapter;
import android.widget.Scroller;
import androidx.recyclerview.widget.GridLayoutManager;
import androidx.recyclerview.widget.RecyclerView;
import com.google.android.material.button.MaterialButton;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class k<S> extends t {

    /* JADX INFO: renamed from: U, reason: collision with root package name */
    public int f1774U;

    /* JADX INFO: renamed from: V, reason: collision with root package name */
    public b f1775V;

    /* JADX INFO: renamed from: W, reason: collision with root package name */
    public o f1776W;

    /* JADX INFO: renamed from: X, reason: collision with root package name */
    public int f1777X;

    /* JADX INFO: renamed from: Y, reason: collision with root package name */
    public c f1778Y;

    /* JADX INFO: renamed from: Z, reason: collision with root package name */
    public RecyclerView f1779Z;

    /* JADX INFO: renamed from: a0, reason: collision with root package name */
    public RecyclerView f1780a0;

    /* JADX INFO: renamed from: b0, reason: collision with root package name */
    public View f1781b0;

    /* JADX INFO: renamed from: c0, reason: collision with root package name */
    public View f1782c0;

    /* JADX INFO: renamed from: d0, reason: collision with root package name */
    public View f1783d0;

    /* JADX INFO: renamed from: e0, reason: collision with root package name */
    public View f1784e0;

    public final void H(o oVar) {
        s sVar = (s) this.f1780a0.getAdapter();
        int iD = sVar.f1823c.g.d(oVar);
        int iD2 = iD - sVar.f1823c.g.d(this.f1776W);
        boolean z2 = Math.abs(iD2) > 3;
        boolean z3 = iD2 > 0;
        this.f1776W = oVar;
        if (z2 && z3) {
            this.f1780a0.Y(iD - 3);
            this.f1780a0.post(new H.b(this, iD, 2));
        } else if (!z2) {
            this.f1780a0.post(new H.b(this, iD, 2));
        } else {
            this.f1780a0.Y(iD + 3);
            this.f1780a0.post(new H.b(this, iD, 2));
        }
    }

    public final void I(int i2) {
        this.f1777X = i2;
        if (i2 == 2) {
            this.f1779Z.getLayoutManager().n0(this.f1776W.f1811i - ((y) this.f1779Z.getAdapter()).f1829c.f1775V.g.f1811i);
            this.f1783d0.setVisibility(0);
            this.f1784e0.setVisibility(8);
            this.f1781b0.setVisibility(8);
            this.f1782c0.setVisibility(8);
            return;
        }
        if (i2 == 1) {
            this.f1783d0.setVisibility(8);
            this.f1784e0.setVisibility(0);
            this.f1781b0.setVisibility(0);
            this.f1782c0.setVisibility(0);
            H(this.f1776W);
        }
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void s(Bundle bundle) {
        super.s(bundle);
        if (bundle == null) {
            bundle = this.f;
        }
        this.f1774U = bundle.getInt("THEME_RES_ID_KEY");
        if (bundle.getParcelable("GRID_SELECTOR_KEY") != null) {
            throw new ClassCastException();
        }
        this.f1775V = (b) bundle.getParcelable("CALENDAR_CONSTRAINTS_KEY");
        if (bundle.getParcelable("DAY_VIEW_DECORATOR_KEY") != null) {
            throw new ClassCastException();
        }
        this.f1776W = (o) bundle.getParcelable("CURRENT_MONTH_KEY");
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final View t(LayoutInflater layoutInflater, ViewGroup viewGroup) {
        int i2;
        int i3;
        B b;
        RecyclerView recyclerView;
        RecyclerView recyclerView2;
        ContextThemeWrapper contextThemeWrapper = new ContextThemeWrapper(h(), this.f1774U);
        this.f1778Y = new c(contextThemeWrapper);
        LayoutInflater layoutInflaterCloneInContext = layoutInflater.cloneInContext(contextThemeWrapper);
        o oVar = this.f1775V.g;
        if (m.K(contextThemeWrapper, R.attr.windowFullscreen)) {
            i2 = com.fortid.cryptowallet.R.layout.mtrl_calendar_vertical;
            i3 = 1;
        } else {
            i2 = com.fortid.cryptowallet.R.layout.mtrl_calendar_horizontal;
            i3 = 0;
        }
        View viewInflate = layoutInflaterCloneInContext.inflate(i2, viewGroup, false);
        Resources resources = C().getResources();
        int dimensionPixelOffset = resources.getDimensionPixelOffset(com.fortid.cryptowallet.R.dimen.mtrl_calendar_navigation_bottom_padding) + resources.getDimensionPixelOffset(com.fortid.cryptowallet.R.dimen.mtrl_calendar_navigation_top_padding) + resources.getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.mtrl_calendar_navigation_height);
        int dimensionPixelSize = resources.getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.mtrl_calendar_days_of_week_height);
        int i4 = p.f1816d;
        viewInflate.setMinimumHeight(dimensionPixelOffset + dimensionPixelSize + (resources.getDimensionPixelOffset(com.fortid.cryptowallet.R.dimen.mtrl_calendar_month_vertical_padding) * (i4 - 1)) + (resources.getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.mtrl_calendar_day_height) * i4) + resources.getDimensionPixelOffset(com.fortid.cryptowallet.R.dimen.mtrl_calendar_bottom_padding));
        GridView gridView = (GridView) viewInflate.findViewById(com.fortid.cryptowallet.R.id.mtrl_calendar_days_of_week);
        J.l(gridView, new N.e(1));
        int i5 = this.f1775V.f1761k;
        gridView.setAdapter((ListAdapter) (i5 > 0 ? new e(i5) : new e()));
        gridView.setNumColumns(oVar.f1812j);
        gridView.setEnabled(false);
        this.f1780a0 = (RecyclerView) viewInflate.findViewById(com.fortid.cryptowallet.R.id.mtrl_calendar_months);
        this.f1780a0.setLayoutManager(new g(this, i3, i3));
        this.f1780a0.setTag("MONTHS_VIEW_GROUP_TAG");
        s sVar = new s(contextThemeWrapper, this.f1775V, new C.g(21, this));
        this.f1780a0.setAdapter(sVar);
        int integer = contextThemeWrapper.getResources().getInteger(com.fortid.cryptowallet.R.integer.mtrl_calendar_year_selector_span);
        RecyclerView recyclerView3 = (RecyclerView) viewInflate.findViewById(com.fortid.cryptowallet.R.id.mtrl_calendar_year_selector_frame);
        this.f1779Z = recyclerView3;
        if (recyclerView3 != null) {
            recyclerView3.setHasFixedSize(true);
            this.f1779Z.setLayoutManager(new GridLayoutManager(integer));
            this.f1779Z.setAdapter(new y(this));
            this.f1779Z.g(new h(this));
        }
        if (viewInflate.findViewById(com.fortid.cryptowallet.R.id.month_navigation_fragment_toggle) != null) {
            MaterialButton materialButton = (MaterialButton) viewInflate.findViewById(com.fortid.cryptowallet.R.id.month_navigation_fragment_toggle);
            materialButton.setTag("SELECTOR_TOGGLE_TAG");
            J.l(materialButton, new H0.f(1, this));
            View viewFindViewById = viewInflate.findViewById(com.fortid.cryptowallet.R.id.month_navigation_previous);
            this.f1781b0 = viewFindViewById;
            viewFindViewById.setTag("NAVIGATION_PREV_TAG");
            View viewFindViewById2 = viewInflate.findViewById(com.fortid.cryptowallet.R.id.month_navigation_next);
            this.f1782c0 = viewFindViewById2;
            viewFindViewById2.setTag("NAVIGATION_NEXT_TAG");
            this.f1783d0 = viewInflate.findViewById(com.fortid.cryptowallet.R.id.mtrl_calendar_year_selector_frame);
            this.f1784e0 = viewInflate.findViewById(com.fortid.cryptowallet.R.id.mtrl_calendar_day_selector_frame);
            I(1);
            materialButton.setText(this.f1776W.c());
            this.f1780a0.h(new i(this, sVar, materialButton));
            materialButton.setOnClickListener(new j(0, this));
            this.f1782c0.setOnClickListener(new f(this, sVar, 1));
            this.f1781b0.setOnClickListener(new f(this, sVar, 0));
        }
        if (!m.K(contextThemeWrapper, R.attr.windowFullscreen) && (recyclerView2 = (b = new B()).f646a) != (recyclerView = this.f1780a0)) {
            d0 d0Var = b.b;
            if (recyclerView2 != null) {
                ArrayList arrayList = recyclerView2.f1548e0;
                if (arrayList != null) {
                    arrayList.remove(d0Var);
                }
                b.f646a.setOnFlingListener(null);
            }
            b.f646a = recyclerView;
            if (recyclerView != null) {
                if (recyclerView.getOnFlingListener() != null) {
                    throw new IllegalStateException("An instance of OnFlingListener already set.");
                }
                b.f646a.h(d0Var);
                b.f646a.setOnFlingListener(b);
                new Scroller(b.f646a.getContext(), new DecelerateInterpolator());
                b.f();
            }
        }
        this.f1780a0.Y(sVar.f1823c.g.d(this.f1776W));
        J.l(this.f1780a0, new N.e(2));
        return viewInflate;
    }

    @Override // androidx.fragment.app.AbstractComponentCallbacksC0075q
    public final void x(Bundle bundle) {
        bundle.putInt("THEME_RES_ID_KEY", this.f1774U);
        bundle.putParcelable("GRID_SELECTOR_KEY", null);
        bundle.putParcelable("CALENDAR_CONSTRAINTS_KEY", this.f1775V);
        bundle.putParcelable("DAY_VIEW_DECORATOR_KEY", null);
        bundle.putParcelable("CURRENT_MONTH_KEY", this.f1776W);
    }
}
