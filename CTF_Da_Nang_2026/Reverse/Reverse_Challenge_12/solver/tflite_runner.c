#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>

typedef struct TfLiteModel TfLiteModel;
typedef struct TfLiteInterpreterOptions TfLiteInterpreterOptions;
typedef struct TfLiteInterpreter TfLiteInterpreter;
typedef struct TfLiteTensor TfLiteTensor;
typedef int TfLiteStatus;

TfLiteModel* TfLiteModelCreateFromFile(const char* model_path);
void TfLiteModelDelete(TfLiteModel* model);
TfLiteInterpreterOptions* TfLiteInterpreterOptionsCreate(void);
void TfLiteInterpreterOptionsDelete(TfLiteInterpreterOptions* options);
void TfLiteInterpreterOptionsSetNumThreads(TfLiteInterpreterOptions* options, int32_t num_threads);
TfLiteInterpreter* TfLiteInterpreterCreate(const TfLiteModel* model, const TfLiteInterpreterOptions* optional_options);
void TfLiteInterpreterDelete(TfLiteInterpreter* interpreter);
TfLiteStatus TfLiteInterpreterAllocateTensors(TfLiteInterpreter* interpreter);
TfLiteStatus TfLiteInterpreterInvoke(TfLiteInterpreter* interpreter);
TfLiteTensor* TfLiteInterpreterGetInputTensor(const TfLiteInterpreter* interpreter, int32_t input_index);
const TfLiteTensor* TfLiteInterpreterGetOutputTensor(const TfLiteInterpreter* interpreter, int32_t output_index);
TfLiteStatus TfLiteTensorCopyFromBuffer(TfLiteTensor* tensor, const void* input_data, size_t input_data_size);
TfLiteStatus TfLiteTensorCopyToBuffer(const TfLiteTensor* output_tensor, void* output_data, size_t output_data_size);
int32_t TfLiteTensorNumDims(const TfLiteTensor* tensor);
int32_t TfLiteTensorDim(const TfLiteTensor* tensor, int32_t dim_index);
size_t TfLiteTensorByteSize(const TfLiteTensor* tensor);
const char* TfLiteTensorName(const TfLiteTensor* tensor);
int TfLiteTensorType(const TfLiteTensor* tensor);

int main(int argc, char** argv) {
  if (argc != 4 || strlen(argv[3]) != 16) { fprintf(stderr, "usage: %s model mode 16chars\n", argv[0]); return 1; }
  TfLiteModel* model = TfLiteModelCreateFromFile(argv[1]);
  if (!model) return 2;
  TfLiteInterpreterOptions* opts = TfLiteInterpreterOptionsCreate();
  TfLiteInterpreterOptionsSetNumThreads(opts, 1);
  TfLiteInterpreter* interp = TfLiteInterpreterCreate(model, opts);
  if (!interp) return 3;
  if (TfLiteInterpreterAllocateTensors(interp) != 0) return 4;
  TfLiteTensor* in = TfLiteInterpreterGetInputTensor(interp, 0);
  const TfLiteTensor* out = TfLiteInterpreterGetOutputTensor(interp, 0);
  fprintf(stderr, "in=%s type=%d bytes=%zu dims=", TfLiteTensorName(in), TfLiteTensorType(in), TfLiteTensorByteSize(in));
  for (int i=0;i<TfLiteTensorNumDims(in);i++) fprintf(stderr, "%d ", TfLiteTensorDim(in,i));
  fprintf(stderr, " out=%s bytes=%zu dims=", TfLiteTensorName(out), TfLiteTensorByteSize(out));
  for (int i=0;i<TfLiteTensorNumDims(out);i++) fprintf(stderr, "%d ", TfLiteTensorDim(out,i));
  fprintf(stderr, "\n");
  float x[16];
  for (int i=0;i<16;i++) {
    unsigned char c = (unsigned char)argv[3][i];
    if (strcmp(argv[2],"raw")==0) x[i]=(float)c;
    else if (strcmp(argv[2],"div255")==0) x[i]=(float)c/255.0f;
    else if (strcmp(argv[2],"printable01")==0) x[i]=((float)c-32.0f)/94.0f;
    else if (strcmp(argv[2],"center255")==0) x[i]=(float)c/127.5f-1.0f;
    else if (strcmp(argv[2],"minus32")==0) x[i]=(float)c-32.0f;
    else x[i]=(float)c;
  }
  if (TfLiteTensorCopyFromBuffer(in, x, sizeof(x)) != 0) return 5;
  if (TfLiteInterpreterInvoke(interp) != 0) return 6;
  float y[2] = {0};
  if (TfLiteTensorCopyToBuffer(out, y, sizeof(y)) != 0) return 7;
  printf("%s %.9g %.9g\n", argv[2], y[0], y[1]);
  TfLiteInterpreterDelete(interp);
  TfLiteInterpreterOptionsDelete(opts);
  TfLiteModelDelete(model);
  return 0;
}
