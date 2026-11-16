package p011i;

import android.view.View;
import android.view.ViewGroup;
import android.widget.BaseAdapter;
import com.fortid.cryptowallet.R;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class h extends BaseAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f2499a = -1;
    public final /* synthetic */ i b;

    public h(i iVar) {
        this.b = iVar;
        a();
    }

    public final void a() {
        m mVar = this.b.f2501c;
        o oVar = mVar.f2527v;
        if (oVar != null) {
            mVar.i();
            ArrayList arrayList = mVar.f2515j;
            int size = arrayList.size();
            for (int i2 = 0; i2 < size; i2++) {
                if (((o) arrayList.get(i2)) == oVar) {
                    this.f2499a = i2;
                    return;
                }
            }
        }
        this.f2499a = -1;
    }

    @Override // android.widget.Adapter
    /* JADX INFO: renamed from: b, reason: merged with bridge method [inline-methods] */
    public final o getItem(int i2) {
        i iVar = this.b;
        m mVar = iVar.f2501c;
        mVar.i();
        ArrayList arrayList = mVar.f2515j;
        iVar.getClass();
        int i3 = this.f2499a;
        if (i3 >= 0 && i2 >= i3) {
            i2++;
        }
        return (o) arrayList.get(i2);
    }

    @Override // android.widget.Adapter
    public final int getCount() {
        i iVar = this.b;
        m mVar = iVar.f2501c;
        mVar.i();
        int size = mVar.f2515j.size();
        iVar.getClass();
        return this.f2499a < 0 ? size : size - 1;
    }

    @Override // android.widget.Adapter
    public final long getItemId(int i2) {
        return i2;
    }

    @Override // android.widget.Adapter
    public final View getView(int i2, View view, ViewGroup viewGroup) {
        if (view == null) {
            view = this.b.b.inflate(R.layout.abc_list_menu_item_layout, viewGroup, false);
        }
        ((z) view).c(getItem(i2));
        return view;
    }

    @Override // android.widget.BaseAdapter
    public final void notifyDataSetChanged() {
        a();
        super.notifyDataSetChanged();
    }
}
