FROM public.ecr.aws/lambda/python:3.13 

COPY model.onnx .
COPY lambda_function.py .

RUN pip install pillow requests onnxruntime

CMD ["lambda_function.lambda_handler"]
