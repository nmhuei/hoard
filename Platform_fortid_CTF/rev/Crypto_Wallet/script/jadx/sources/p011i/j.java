package p011i;

import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.BaseAdapter;
import androidx.appcompat.view.menu.ListMenuItemView;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class j extends BaseAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final m f2504a;
    public int b = -1;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f2505c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final boolean f2506d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final LayoutInflater f2507e;
    public final int f;

    public j(m mVar, LayoutInflater layoutInflater, boolean z2, int i2) {
        this.f2506d = z2;
        this.f2507e = layoutInflater;
        this.f2504a = mVar;
        this.f = i2;
        a();
    }

    public final void a() {
        m mVar = this.f2504a;
        o oVar = mVar.f2527v;
        if (oVar != null) {
            mVar.i();
            ArrayList arrayList = mVar.f2515j;
            int size = arrayList.size();
            for (int i2 = 0; i2 < size; i2++) {
                if (((o) arrayList.get(i2)) == oVar) {
                    this.b = i2;
                    return;
                }
            }
        }
        this.b = -1;
    }

    @Override // android.widget.Adapter
    /* JADX INFO: renamed from: b, reason: merged with bridge method [inline-methods] */
    public final o getItem(int i2) {
        ArrayList arrayListL;
        m mVar = this.f2504a;
        if (this.f2506d) {
            mVar.i();
            arrayListL = mVar.f2515j;
        } else {
            arrayListL = mVar.l();
        }
        int i3 = this.b;
        if (i3 >= 0 && i2 >= i3) {
            i2++;
        }
        return (o) arrayListL.get(i2);
    }

    @Override // android.widget.Adapter
    public final int getCount() {
        ArrayList arrayListL;
        m mVar = this.f2504a;
        if (this.f2506d) {
            mVar.i();
            arrayListL = mVar.f2515j;
        } else {
            arrayListL = mVar.l();
        }
        return this.b < 0 ? arrayListL.size() : arrayListL.size() - 1;
    }

    @Override // android.widget.Adapter
    public final long getItemId(int i2) {
        return i2;
    }

    @Override // android.widget.Adapter
    public final View getView(int i2, View view, ViewGroup viewGroup) {
        boolean z2 = false;
        if (view == null) {
            view = this.f2507e.inflate(this.f, viewGroup, false);
        }
        int i3 = getItem(i2).b;
        int i4 = i2 - 1;
        int i5 = i4 >= 0 ? getItem(i4).b : i3;
        ListMenuItemView listMenuItemView = (ListMenuItemView) view;
        if (this.f2504a.m() && i3 != i5) {
            z2 = true;
        }
        listMenuItemView.setGroupDividerEnabled(z2);
        z zVar = (z) view;
        if (this.f2505c) {
            listMenuItemView.setForceShowIcon(true);
        }
        zVar.c(getItem(i2));
        return view;
    }

    @Override // android.widget.BaseAdapter
    public final void notifyDataSetChanged() {
        a();
        super.notifyDataSetChanged();
    }
}
