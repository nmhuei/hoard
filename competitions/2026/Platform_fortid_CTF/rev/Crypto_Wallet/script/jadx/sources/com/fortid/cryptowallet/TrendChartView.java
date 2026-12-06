package com.fortid.cryptowallet;

import T0.c;
import android.content.Context;
import android.graphics.Canvas;
import android.graphics.LinearGradient;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.Shader;
import android.util.AttributeSet;
import android.view.View;
import java.util.NoSuchElementException;

/* JADX INFO: loaded from: classes.dex */
public final class TrendChartView extends View {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final float[] f1630a;
    public final Paint b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Paint f1631c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final Paint f1632d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final Paint f1633e;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public TrendChartView(Context context, AttributeSet attributeSet) {
        super(context, attributeSet, 0);
        c.e(context, "context");
        this.f1630a = new float[]{0.34f, 0.29f, 0.42f, 0.38f, 0.57f, 0.51f, 0.64f, 0.6f, 0.75f, 0.7f, 0.84f, 0.93f};
        Paint paint = new Paint(1);
        paint.setColor(context.getColor(R.color.stroke));
        paint.setStrokeWidth(1.2f);
        paint.setAlpha(150);
        this.b = paint;
        Paint paint2 = new Paint(1);
        paint2.setColor(context.getColor(R.color.primary));
        paint2.setStrokeCap(Paint.Cap.ROUND);
        paint2.setStrokeJoin(Paint.Join.ROUND);
        paint2.setStyle(Paint.Style.STROKE);
        paint2.setStrokeWidth(5.0f);
        this.f1631c = paint2;
        Paint paint3 = new Paint(1);
        Paint.Style style = Paint.Style.FILL;
        paint3.setStyle(style);
        this.f1632d = paint3;
        Paint paint4 = new Paint(1);
        paint4.setColor(context.getColor(R.color.primary));
        paint4.setStyle(style);
        this.f1633e = paint4;
    }

    @Override // android.view.View
    public final void onDraw(Canvas canvas) {
        c.e(canvas, "canvas");
        super.onDraw(canvas);
        if (getWidth() <= 0 || getHeight() <= 0) {
            return;
        }
        float paddingLeft = getPaddingLeft() + 4.0f;
        float width = (getWidth() - getPaddingRight()) - 4.0f;
        float paddingTop = getPaddingTop() + 8.0f;
        float height = (getHeight() - getPaddingBottom()) - 10.0f;
        float f = width - paddingLeft;
        float f2 = height - paddingTop;
        int i2 = 0;
        for (int i3 = 0; i3 < 4; i3++) {
            float f3 = ((i3 / 3.0f) * f2) + paddingTop;
            canvas.drawLine(paddingLeft, f3, width, f3, this.b);
        }
        Path path = new Path();
        Path path2 = new Path();
        float[] fArr = this.f1630a;
        int length = fArr.length;
        int i4 = 0;
        while (i2 < length) {
            float f4 = fArr[i2];
            int i5 = i4 + 1;
            int i6 = length;
            float length2 = ((i4 / (fArr.length - 1)) * f) + paddingLeft;
            float f5 = height - (f4 * f2);
            if (i4 == 0) {
                path.moveTo(length2, f5);
                path2.moveTo(length2, height);
                path2.lineTo(length2, f5);
            } else {
                path.lineTo(length2, f5);
                path2.lineTo(length2, f5);
            }
            i2++;
            i4 = i5;
            length = i6;
        }
        path2.lineTo(width, height);
        path2.close();
        Paint paint = this.f1632d;
        paint.setShader(new LinearGradient(0.0f, paddingTop, 0.0f, height, getContext().getColor(R.color.primary), getContext().getColor(R.color.surface), Shader.TileMode.CLAMP));
        paint.setAlpha(70);
        canvas.drawPath(path2, paint);
        paint.setShader(null);
        canvas.drawPath(path, this.f1631c);
        if (fArr.length == 0) {
            throw new NoSuchElementException("Array is empty.");
        }
        float f6 = height - (f2 * fArr[fArr.length - 1]);
        Paint paint2 = this.f1633e;
        Paint paint3 = new Paint(paint2);
        paint3.setAlpha(55);
        canvas.drawCircle(width, f6, 14.0f, paint3);
        canvas.drawCircle(width, f6, 8.0f, paint2);
    }
}
