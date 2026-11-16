package androidx.activity;

import android.os.Bundle;
import androidx.fragment.app.C0076s;
import java.util.ArrayList;
import java.util.HashMap;
import p006e.AbstractActivityC0104h;

/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class f implements p000a.b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f935a;
    public final /* synthetic */ AbstractActivityC0104h b;

    public /* synthetic */ f(AbstractActivityC0104h abstractActivityC0104h, int i2) {
        this.f935a = i2;
        this.b = abstractActivityC0104h;
    }

    @Override // p000a.b
    public final void a() {
        switch (this.f935a) {
            case 0:
                AbstractActivityC0104h abstractActivityC0104h = this.b;
                Bundle bundleC = ((a0.e) abstractActivityC0104h.f947e.f888c).c("android:support:activity-result");
                if (bundleC != null) {
                    g gVar = abstractActivityC0104h.f950j;
                    gVar.getClass();
                    ArrayList<Integer> integerArrayList = bundleC.getIntegerArrayList("KEY_COMPONENT_ACTIVITY_REGISTERED_RCS");
                    ArrayList<String> stringArrayList = bundleC.getStringArrayList("KEY_COMPONENT_ACTIVITY_REGISTERED_KEYS");
                    if (stringArrayList != null && integerArrayList != null) {
                        gVar.f938d = bundleC.getStringArrayList("KEY_COMPONENT_ACTIVITY_LAUNCHED_KEYS");
                        Bundle bundle = bundleC.getBundle("KEY_COMPONENT_ACTIVITY_PENDING_RESULT");
                        Bundle bundle2 = gVar.g;
                        bundle2.putAll(bundle);
                        for (int i2 = 0; i2 < stringArrayList.size(); i2++) {
                            String str = stringArrayList.get(i2);
                            HashMap map = gVar.b;
                            boolean zContainsKey = map.containsKey(str);
                            HashMap map2 = gVar.f936a;
                            if (zContainsKey) {
                                Integer num = (Integer) map.remove(str);
                                if (!bundle2.containsKey(str)) {
                                    map2.remove(num);
                                }
                            }
                            Integer num2 = integerArrayList.get(i2);
                            num2.intValue();
                            String str2 = stringArrayList.get(i2);
                            map2.put(num2, str2);
                            map.put(str2, num2);
                        }
                        break;
                    }
                }
                break;
            default:
                C0076s c0076s = (C0076s) this.b.f2152r.b;
                c0076s.f1429j.b(c0076s, c0076s, null);
                break;
        }
    }
}
