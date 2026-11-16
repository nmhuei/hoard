package B;

import android.content.Context;
import android.graphics.Typeface;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import androidx.profileinstaller.ProfileInstallerInitializer;
import com.fortid.cryptowallet.MainActivity;
import com.fortid.cryptowallet.R;
import com.google.android.material.textfield.TextInputEditText;
import java.io.Serializable;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.Random;

/* JADX INFO: loaded from: classes.dex */
public final /* synthetic */ class l implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f28a;
    public final /* synthetic */ Object b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ Object f29c;

    public /* synthetic */ l(Object obj, int i2, Object obj2) {
        this.f28a = i2;
        this.b = obj;
        this.f29c = obj2;
    }

    @Override // java.lang.Runnable
    public final void run() {
        Object bVar;
        int i2 = 0;
        Object obj = this.f29c;
        Object obj2 = this.b;
        switch (this.f28a) {
            case 0:
                ((b) obj2).h((Typeface) obj);
                return;
            case 1:
                ((ProfileInstallerInitializer) obj2).getClass();
                (Build.VERSION.SDK_INT >= 28 ? X.k.a(Looper.getMainLooper()) : new Handler(Looper.getMainLooper())).postDelayed(new X.h((Context) obj, i2), new Random().nextInt(Math.max(1000, 1)) + 5000);
                return;
            case 2:
                Runnable runnable = (Runnable) obj;
                p006e.l lVar = (p006e.l) obj2;
                lVar.getClass();
                try {
                    runnable.run();
                    return;
                } finally {
                    lVar.a();
                }
            case 3:
                MainActivity mainActivity = (MainActivity) obj2;
                ArrayList arrayList = (ArrayList) obj;
                int i3 = MainActivity.f1624C;
                try {
                    bVar = mainActivity.z(arrayList);
                    break;
                } catch (Throwable th) {
                    bVar = new L0.b(th);
                }
                mainActivity.runOnUiThread(new l(mainActivity, 4, bVar));
                return;
            default:
                int i4 = MainActivity.f1624C;
                MainActivity mainActivity2 = (MainActivity) obj2;
                mainActivity2.y(false);
                Serializable serializable = (Serializable) obj;
                if ((serializable instanceof L0.b ? ((L0.b) serializable).g : null) != null) {
                    mainActivity2.v();
                    return;
                }
                String str = (String) serializable;
                if (str == null) {
                    mainActivity2.v();
                    return;
                }
                mainActivity2.w();
                Iterator it = mainActivity2.f1628y.iterator();
                while (it.hasNext()) {
                    ((TextInputEditText) it.next()).clearFocus();
                }
                p012i0.a aVar = mainActivity2.f1627x;
                if (aVar == null) {
                    T0.c.g();
                    throw null;
                }
                aVar.f2581j.setText(R.string.unlocked);
                p012i0.a aVar2 = mainActivity2.f1627x;
                if (aVar2 == null) {
                    T0.c.g();
                    throw null;
                }
                aVar2.f2581j.setTextColor(mainActivity2.getColor(R.color.primary));
                p012i0.a aVar3 = mainActivity2.f1627x;
                if (aVar3 == null) {
                    T0.c.g();
                    throw null;
                }
                aVar3.f2576c.setText("Account 1 · Portfolio restored");
                p012i0.a aVar4 = mainActivity2.f1627x;
                if (aVar4 == null) {
                    T0.c.g();
                    throw null;
                }
                aVar4.f2577d.setText("0xdc7d8b278af5f31fed5fe68f50be6d02404fb522");
                p012i0.a aVar5 = mainActivity2.f1627x;
                if (aVar5 == null) {
                    T0.c.g();
                    throw null;
                }
                aVar5.f.setText(str);
                p012i0.a aVar6 = mainActivity2.f1627x;
                if (aVar6 == null) {
                    T0.c.g();
                    throw null;
                }
                aVar6.g.setVisibility(8);
                p012i0.a aVar7 = mainActivity2.f1627x;
                if (aVar7 == null) {
                    T0.c.g();
                    throw null;
                }
                aVar7.f2578e.setVisibility(0);
                p012i0.a aVar8 = mainActivity2.f1627x;
                if (aVar8 != null) {
                    aVar8.f2580i.post(new G0.f(10, mainActivity2));
                    return;
                } else {
                    T0.c.g();
                    throw null;
                }
        }
    }
}
