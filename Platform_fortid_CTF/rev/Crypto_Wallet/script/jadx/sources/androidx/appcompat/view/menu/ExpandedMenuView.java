package androidx.appcompat.view.menu;

import K.C0018j;
import android.R;
import android.content.Context;
import android.content.res.TypedArray;
import android.util.AttributeSet;
import android.view.View;
import android.widget.AdapterView;
import android.widget.ListView;
import p011i.A;
import p011i.l;
import p011i.m;
import p011i.o;

/* JADX INFO: loaded from: classes.dex */
public final class ExpandedMenuView extends ListView implements l, A, AdapterView.OnItemClickListener {
    public static final int[] b = {R.attr.background, R.attr.divider};

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public m f991a;

    public ExpandedMenuView(Context context, AttributeSet attributeSet) {
        super(context, attributeSet);
        setOnItemClickListener(this);
        C0018j c0018jQ = C0018j.q(context, attributeSet, b, R.attr.listViewStyle);
        TypedArray typedArray = (TypedArray) c0018jQ.f460c;
        if (typedArray.hasValue(0)) {
            setBackgroundDrawable(c0018jQ.h(0));
        }
        if (typedArray.hasValue(1)) {
            setDivider(c0018jQ.h(1));
        }
        c0018jQ.s();
    }

    @Override // p011i.A
    public final void a(m mVar) {
        this.f991a = mVar;
    }

    @Override // p011i.l
    public final boolean b(o oVar) {
        return this.f991a.q(oVar, null, 0);
    }

    public int getWindowAnimations() {
        return 0;
    }

    @Override // android.widget.ListView, android.widget.AbsListView, android.widget.AdapterView, android.view.ViewGroup, android.view.View
    public final void onDetachedFromWindow() {
        super.onDetachedFromWindow();
        setChildrenDrawingCacheEnabled(false);
    }

    @Override // android.widget.AdapterView.OnItemClickListener
    public final void onItemClick(AdapterView adapterView, View view, int i2, long j2) {
        b((o) getAdapter().getItem(i2));
    }
}
