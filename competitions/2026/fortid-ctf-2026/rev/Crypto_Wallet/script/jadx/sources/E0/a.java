package E0;

import android.graphics.Paint;
import android.graphics.Path;

/* JADX INFO: loaded from: classes.dex */
public final class a {

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public static final int[] f79i = new int[3];

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public static final float[] f80j = {0.0f, 0.5f, 1.0f};

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public static final int[] f81k = new int[4];

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public static final float[] f82l = {0.0f, 0.0f, 0.5f, 1.0f};

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Paint f83a;
    public final Paint b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Paint f84c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f85d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f86e;
    public int f;
    public final Path g = new Path();

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final Paint f87h;

    public a() {
        Paint paint = new Paint();
        this.f87h = paint;
        this.f83a = new Paint();
        a(-16777216);
        paint.setColor(0);
        Paint paint2 = new Paint(4);
        this.b = paint2;
        paint2.setStyle(Paint.Style.FILL);
        this.f84c = new Paint(paint2);
    }

    public final void a(int i2) {
        this.f85d = C.a.d(i2, 68);
        this.f86e = C.a.d(i2, 20);
        this.f = C.a.d(i2, 0);
        this.f83a.setColor(this.f85d);
    }
}
