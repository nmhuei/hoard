package H;

import android.content.Context;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Objects;
import java.util.concurrent.Callable;

/* JADX INFO: loaded from: classes.dex */
public final class g implements Callable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f197a;
    public final /* synthetic */ String b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ Context f198c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ int f199d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ Object f200e;

    public /* synthetic */ g(String str, Context context, Object obj, int i2, int i3) {
        this.f197a = i3;
        this.b = str;
        this.f198c = context;
        this.f200e = obj;
        this.f199d = i2;
    }

    @Override // java.util.concurrent.Callable
    public final Object call() {
        switch (this.f197a) {
            case 0:
                Object[] objArr = {(f) this.f200e};
                ArrayList arrayList = new ArrayList(1);
                Object obj = objArr[0];
                Objects.requireNonNull(obj);
                arrayList.add(obj);
                return j.b(this.b, this.f198c, Collections.unmodifiableList(arrayList), this.f199d);
            default:
                try {
                    return j.b(this.b, this.f198c, (List) this.f200e, this.f199d);
                } catch (Throwable unused) {
                    return new i(-3);
                }
        }
    }
}
