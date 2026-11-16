package a0;

import android.os.Bundle;
import com.fortid.cryptowallet.MainActivity;
import java.util.ArrayList;
import java.util.LinkedHashSet;

/* JADX INFO: loaded from: classes.dex */
public final class a implements d {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f881a = 0;
    public final Object b;

    public a(e eVar) {
        T0.c.e(eVar, "registry");
        this.b = new LinkedHashSet();
        eVar.e("androidx.savedstate.Restarter", this);
    }

    @Override // a0.d
    public final Bundle a() {
        switch (this.f881a) {
            case 0:
                Bundle bundle = new Bundle();
                bundle.putStringArrayList("classes_to_restore", new ArrayList<>((LinkedHashSet) this.b));
                return bundle;
            default:
                Bundle bundle2 = new Bundle();
                ((MainActivity) this.b).l().getClass();
                return bundle2;
        }
    }

    public a(MainActivity mainActivity) {
        this.b = mainActivity;
    }
}
