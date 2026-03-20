from ultralytics import YOLO
import multiprocessing
def main():
    # Create a new YOLO model from scratch with C2f_DCNv2 and SPPF_LSKA
    model = YOLO('ultralytics/cfg/models/v8/yolov8-pcb.yaml')

    # Train the model using the 'coco8.yaml' dataset for 3 epochs
    results = model.train(data='datasets/chongcao/mydata.yaml', epochs=150,workers=4,batch=16)

    # Evaluate the model's performance on the validation set
    results = model.val()


    # # Perform object detection on an image using the model
    # results = model('https://ultralytics.com/images/bus.jpg')
    #
    # # Export the model to ONNX format
    # success = model.export(format='onnx')
if __name__ == '__main__':
    multiprocessing.freeze_support()
    main()