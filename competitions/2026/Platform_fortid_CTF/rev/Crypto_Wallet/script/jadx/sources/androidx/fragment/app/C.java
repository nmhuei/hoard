package androidx.fragment.app;

import android.content.Intent;
import java.util.ArrayList;
import java.util.Iterator;

/* JADX INFO: loaded from: classes.dex */
public final class C extends P.e {
    public final /* synthetic */ int g;

    public /* synthetic */ C(int i2) {
        this.g = i2;
    }

    @Override // P.e
    public final Object N(int i2, Intent intent) {
        switch (this.g) {
            case 0:
                return new androidx.activity.result.a(i2, intent);
            case 1:
                M0.m mVar = M0.m.g;
                if (i2 != -1 || intent == null) {
                    return mVar;
                }
                String[] stringArrayExtra = intent.getStringArrayExtra("androidx.activity.result.contract.extra.PERMISSIONS");
                int[] intArrayExtra = intent.getIntArrayExtra("androidx.activity.result.contract.extra.PERMISSION_GRANT_RESULTS");
                if (intArrayExtra == null || stringArrayExtra == null) {
                    return mVar;
                }
                ArrayList arrayList = new ArrayList(intArrayExtra.length);
                for (int i3 : intArrayExtra) {
                    arrayList.add(Boolean.valueOf(i3 == 0));
                }
                ArrayList arrayList2 = new ArrayList();
                for (String str : stringArrayExtra) {
                    if (str != null) {
                        arrayList2.add(str);
                    }
                }
                Iterator it = arrayList2.iterator();
                Iterator it2 = arrayList.iterator();
                ArrayList arrayList3 = new ArrayList(Math.min(M0.e.A0(arrayList2), M0.e.A0(arrayList)));
                while (it.hasNext() && it2.hasNext()) {
                    arrayList3.add(new L0.a(it.next(), it2.next()));
                }
                return M0.r.B0(arrayList3);
            default:
                return new androidx.activity.result.a(i2, intent);
        }
    }
}
