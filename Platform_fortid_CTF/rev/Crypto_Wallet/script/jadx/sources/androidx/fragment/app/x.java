package androidx.fragment.app;

import android.util.Log;
import java.util.ArrayList;
import java.util.Map;

/* JADX INFO: loaded from: classes.dex */
public final class x {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f1438a;
    public final /* synthetic */ G b;

    public /* synthetic */ x(G g, int i2) {
        this.f1438a = i2;
        this.b = g;
    }

    public final void a(Object obj) {
        switch (this.f1438a) {
            case 0:
                Map map = (Map) obj;
                ArrayList arrayList = new ArrayList(map.values());
                int[] iArr = new int[arrayList.size()];
                for (int i2 = 0; i2 < arrayList.size(); i2++) {
                    iArr[i2] = ((Boolean) arrayList.get(i2)).booleanValue() ? 0 : -1;
                }
                G g = this.b;
                D d2 = (D) g.f1239C.pollFirst();
                if (d2 == null) {
                    Log.w("FragmentManager", "No permissions were requested for " + this);
                } else {
                    H0.n nVar = g.f1250c;
                    String str = d2.g;
                    if (nVar.e(str) == null) {
                        Log.w("FragmentManager", "Permission request result delivered for unknown Fragment " + str);
                    }
                }
                break;
            case 1:
                androidx.activity.result.a aVar = (androidx.activity.result.a) obj;
                G g2 = this.b;
                D d3 = (D) g2.f1239C.pollFirst();
                if (d3 == null) {
                    Log.w("FragmentManager", "No Activities were started for result for " + this);
                } else {
                    H0.n nVar2 = g2.f1250c;
                    String str2 = d3.g;
                    AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075qE = nVar2.e(str2);
                    if (abstractComponentCallbacksC0075qE == null) {
                        Log.w("FragmentManager", "Activity result delivered for unknown Fragment " + str2);
                    } else {
                        abstractComponentCallbacksC0075qE.q(d3.f1231h, aVar.g, aVar.f968h);
                    }
                }
                break;
            default:
                androidx.activity.result.a aVar2 = (androidx.activity.result.a) obj;
                G g3 = this.b;
                D d4 = (D) g3.f1239C.pollFirst();
                if (d4 == null) {
                    Log.w("FragmentManager", "No IntentSenders were started for " + this);
                } else {
                    H0.n nVar3 = g3.f1250c;
                    String str3 = d4.g;
                    AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075qE2 = nVar3.e(str3);
                    if (abstractComponentCallbacksC0075qE2 == null) {
                        Log.w("FragmentManager", "Intent Sender result delivered for unknown Fragment " + str3);
                    } else {
                        abstractComponentCallbacksC0075qE2.q(d4.f1231h, aVar2.g, aVar2.f968h);
                    }
                }
                break;
        }
    }
}
