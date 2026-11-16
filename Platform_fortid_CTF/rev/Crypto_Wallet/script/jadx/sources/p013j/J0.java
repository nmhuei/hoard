package p013j;

import android.content.Context;
import android.graphics.drawable.Drawable;
import android.view.KeyEvent;
import android.view.MotionEvent;
import android.widget.HeaderViewListAdapter;
import android.widget.ListAdapter;
import androidx.appcompat.view.menu.ListMenuItemView;
import p011i.j;
import p011i.m;
import p011i.o;

/* JADX INFO: loaded from: classes.dex */
public final class J0 extends C0148s0 {

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final int f2629m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final int f2630n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public G0 f2631o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public o f2632p;

    public J0(Context context, boolean z2) {
        super(context, z2);
        if (1 == context.getResources().getConfiguration().getLayoutDirection()) {
            this.f2629m = 21;
            this.f2630n = 22;
        } else {
            this.f2629m = 22;
            this.f2630n = 21;
        }
    }

    @Override // p013j.C0148s0, android.view.View
    public final boolean onHoverEvent(MotionEvent motionEvent) {
        j jVar;
        int headersCount;
        int iPointToPosition;
        int i2;
        if (this.f2631o != null) {
            ListAdapter adapter = getAdapter();
            if (adapter instanceof HeaderViewListAdapter) {
                HeaderViewListAdapter headerViewListAdapter = (HeaderViewListAdapter) adapter;
                headersCount = headerViewListAdapter.getHeadersCount();
                jVar = (j) headerViewListAdapter.getWrappedAdapter();
            } else {
                jVar = (j) adapter;
                headersCount = 0;
            }
            o oVarB = (motionEvent.getAction() == 10 || (iPointToPosition = pointToPosition((int) motionEvent.getX(), (int) motionEvent.getY())) == -1 || (i2 = iPointToPosition - headersCount) < 0 || i2 >= jVar.getCount()) ? null : jVar.getItem(i2);
            o oVar = this.f2632p;
            if (oVar != oVarB) {
                m mVar = jVar.f2504a;
                if (oVar != null) {
                    this.f2631o.p(mVar, oVar);
                }
                this.f2632p = oVarB;
                if (oVarB != null) {
                    this.f2631o.j(mVar, oVarB);
                }
            }
        }
        return super.onHoverEvent(motionEvent);
    }

    @Override // android.widget.ListView, android.widget.AbsListView, android.view.View, android.view.KeyEvent.Callback
    public final boolean onKeyDown(int i2, KeyEvent keyEvent) {
        ListMenuItemView listMenuItemView = (ListMenuItemView) getSelectedView();
        if (listMenuItemView != null && i2 == this.f2629m) {
            if (listMenuItemView.isEnabled() && listMenuItemView.getItemData().hasSubMenu()) {
                performItemClick(listMenuItemView, getSelectedItemPosition(), getSelectedItemId());
            }
            return true;
        }
        if (listMenuItemView == null || i2 != this.f2630n) {
            return super.onKeyDown(i2, keyEvent);
        }
        setSelection(-1);
        ListAdapter adapter = getAdapter();
        (adapter instanceof HeaderViewListAdapter ? (j) ((HeaderViewListAdapter) adapter).getWrappedAdapter() : (j) adapter).f2504a.c(false);
        return true;
    }

    public void setHoverListener(G0 g0) {
        this.f2631o = g0;
    }

    @Override // p013j.C0148s0, android.widget.AbsListView
    public /* bridge */ /* synthetic */ void setSelector(Drawable drawable) {
        super.setSelector(drawable);
    }
}
