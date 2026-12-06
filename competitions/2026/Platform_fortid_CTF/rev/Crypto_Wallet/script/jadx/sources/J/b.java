package J;

/* JADX INFO: loaded from: classes.dex */
public class b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f393a;
    public final Object[] b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f394c;

    public b(int i2) {
        this.f393a = 0;
        if (i2 <= 0) {
            throw new IllegalArgumentException("The max pool size must be > 0");
        }
        this.b = new Object[i2];
    }

    public Object a() {
        switch (this.f393a) {
            case 0:
                int i2 = this.f394c;
                if (i2 <= 0) {
                    return null;
                }
                int i3 = i2 - 1;
                Object[] objArr = this.b;
                Object obj = objArr[i3];
                T0.c.c(obj, "null cannot be cast to non-null type T of androidx.core.util.Pools.SimplePool");
                objArr[i3] = null;
                this.f394c--;
                return obj;
            default:
                int i4 = this.f394c;
                if (i4 <= 0) {
                    return null;
                }
                int i5 = i4 - 1;
                Object[] objArr2 = this.b;
                Object obj2 = objArr2[i5];
                objArr2[i5] = null;
                this.f394c = i4 - 1;
                return obj2;
        }
    }

    public void b(p030s.c cVar) {
        int i2 = this.f394c;
        Object[] objArr = this.b;
        if (i2 < objArr.length) {
            objArr[i2] = cVar;
            this.f394c = i2 + 1;
        }
    }

    public boolean c(Object obj) {
        Object[] objArr;
        boolean z2;
        T0.c.e(obj, "instance");
        int i2 = this.f394c;
        int i3 = 0;
        while (true) {
            objArr = this.b;
            if (i3 >= i2) {
                z2 = false;
                break;
            }
            if (objArr[i3] == obj) {
                z2 = true;
                break;
            }
            i3++;
        }
        if (z2) {
            throw new IllegalStateException("Already in the pool!");
        }
        int i4 = this.f394c;
        if (i4 >= objArr.length) {
            return false;
        }
        objArr[i4] = obj;
        this.f394c = i4 + 1;
        return true;
    }

    public b() {
        this.f393a = 1;
        this.b = new Object[256];
    }
}
